#!/usr/bin/env python3
"""Docx -> Guideline pages: the conversion library behind
scripts/build_from_docx.py (run that script; this one forwards to it).

What the conversion does (content is converted, never rewritten):
  * pandoc parses the export (tracked changes accepted, comments dropped);
  * the document is split at every Heading 1 (or --level); text before the
    first heading goes to docs/guideline/index.md;
  * a section with Heading 2 subsections becomes a folder: index.md holds the
    text before the first subsection plus links to the subsections, and each
    subsection gets its own page (NN-section/subsection.md);
  * headings, tables, footnotes (kept per section) and figures with captions
    are preserved; images are extracted to docs/assets/guideline-media/
    and large ones re-encoded as WebP;
  * the Doc's own table of contents is dropped (the site has navigation);
  * indented paragraphs (read by pandoc as block quotes) become normal
    paragraphs, unless --keep-quotes is given;
  * internal links (e.g. "see section 3") are pointed at the right page and
    heading;
  * the "Guideline" nav block in mkdocs.yml, the overview page and the section
    list of the "Feedback on a section" issue template are regenerated.

Previously generated section pages (docs/guideline/NN-*.md and NN-*/) are
replaced.
Requires pandoc >= 3.1: from `pip install pypandoc_binary` (in
requirements.txt) or a system install on PATH.
"""
import argparse
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "source"
GUIDE = ROOT / "docs" / "guideline"
MEDIA = ROOT / "docs" / "assets" / "guideline-media"
MKDOCS_YML = ROOT / "mkdocs.yml"
ISSUE_TEMPLATE = ROOT / ".github" / "ISSUE_TEMPLATE" / "feedback-section.yml"

# Markdown dialect that Python-Markdown (+ the extensions in mkdocs.yml)
# reads natively: footnotes, pipe tables, {#id} on headings, ^sup^, ~sub~,
# ~~strike~~, definition lists. Tables pandoc cannot express as pipe tables
# (merged or multi-paragraph cells) are written as HTML tables.
WRITER = ("markdown_strict+pipe_tables+footnotes+header_attributes+raw_html"
          "+superscript+subscript+strikeout+definition_lists"
          "+fenced_code_blocks+backtick_code_blocks")


# --------------------------------------------------------------------------- #
# pandoc helpers
# --------------------------------------------------------------------------- #
def find_pandoc() -> str:
    exe = shutil.which("pandoc")
    if exe:
        return exe
    try:
        import pypandoc  # type: ignore
        return pypandoc.get_pandoc_path()
    except Exception:
        sys.exit("pandoc not found: `pip install -r requirements.txt` "
                 "or install pandoc from https://pandoc.org/installing.html")


def pandoc(args, stdin=None, cwd=None) -> str:
    res = subprocess.run([find_pandoc(), *args], input=stdin, capture_output=True,
                         text=True, encoding="utf-8", cwd=cwd)
    if res.returncode != 0:
        sys.exit(f"pandoc failed:\n{res.stderr}")
    if res.stderr.strip():
        print(res.stderr.strip(), file=sys.stderr)
    return res.stdout


def stringify(node) -> str:
    """Plain text of an AST fragment."""
    if isinstance(node, list):
        return "".join(stringify(n) for n in node)
    if not isinstance(node, dict):
        return ""
    t, c = node.get("t"), node.get("c")
    if t == "Str":
        return c
    if t in ("Space", "SoftBreak", "LineBreak"):
        return " "
    if t in ("Code", "Math"):
        return c[1]
    if t == "Note":
        return ""
    if isinstance(c, list):
        return "".join(stringify(x) for x in c if isinstance(x, (list, dict)))
    return ""


def walk(node, fn):
    """Depth-first walk calling fn(dict) on every element."""
    if isinstance(node, list):
        for n in node:
            walk(n, fn)
    elif isinstance(node, dict):
        fn(node)
        c = node.get("c")
        if isinstance(c, (list, dict)):
            walk(c, fn)


def slugify(text: str, maxlen: int = 50) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"^[\d.\s]+", "", text)            # drop "1." / "2.3 " numbering
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    if len(text) > maxlen:                            # cut at a word boundary
        text = text[:maxlen + 1].rsplit("-", 1)[0]
    return text.strip("-") or "section"


def toc_slug(value: str) -> str:
    """Heading anchor as Python-Markdown's toc extension makes it."""
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    value = re.sub(r"[^\w\s-]", "", value).strip().lower()
    return re.sub(r"[-\s]+", "-", value)


# --------------------------------------------------------------------------- #
# AST transformations
# --------------------------------------------------------------------------- #
def fix_images(blocks, page_dir: Path) -> None:
    """Make image paths relative to the page and drop size attributes
    (pandoc would otherwise emit raw <img> tags MkDocs cannot rewrite)."""
    def fn(el):
        if el.get("t") == "Image":
            attr, _alt, target = el["c"]
            attr[2] = []                       # key-values: width/height
            src = target[0]
            p = Path(src)
            if not p.is_absolute():
                p = (ROOT / p).resolve()
            if p.exists():
                target[0] = Path(rel(p, page_dir)).as_posix()
    walk(blocks, fn)


def drop_doc_toc(blocks, min_run: int = 3):
    """Remove the Google Doc's own table of contents: a run of paragraphs
    that each contain nothing but one internal link (e.g. "1.1 Scope  4").
    The website has its own navigation, and page numbers mean nothing there."""
    def is_toc_entry(b):
        if b.get("t") not in ("Para", "Plain"):
            return False
        inl = [x for x in b["c"] if x.get("t") not in ("Space", "SoftBreak", "LineBreak")]
        return (len(inl) == 1 and inl[0].get("t") == "Link"
                and inl[0]["c"][2][0].startswith("#"))
    out, run = [], []
    for b in blocks + [{"t": "Null"}]:
        if is_toc_entry(b):
            run.append(b)
            continue
        if len(run) < min_run:
            out.extend(run)
        else:
            print(f"  dropped the Doc's table of contents ({len(run)} entries)")
        run = []
        if b.get("t") != "Null":
            out.append(b)
    return out


def unwrap_quotes(blocks):
    """Google Docs exports indented paragraphs as Word indentation, which
    pandoc reads as block quotes. Turn them back into normal paragraphs
    (disable with --keep-quotes if the Doc uses real quotations)."""
    out = []
    for b in blocks:
        t, c = b.get("t"), b.get("c")
        if t == "BlockQuote":
            out.extend(unwrap_quotes(c))
            continue
        if t == "Div":
            c[1] = unwrap_quotes(c[1])
        out.append(b)
    return out


def optimize_media(blocks, max_kb: int = 300, max_px: int = 1600) -> None:
    """Re-encode large extracted raster images as WebP (resized to at most
    `max_px` on the long side) and point the image references at them."""
    try:
        from PIL import Image as PILImage
    except ImportError:
        print("  ! Pillow not installed – images left unoptimised")
        return
    done = {}
    for p in sorted(MEDIA.rglob("*")):
        if p.suffix.lower() not in (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff"):
            continue
        if p.stat().st_size <= max_kb * 1024:
            continue
        im = PILImage.open(p)
        im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
        im.thumbnail((max_px, max_px), PILImage.LANCZOS)
        dst = p.with_suffix(".webp")
        im.save(dst, "WEBP", quality=85, method=6)
        print(f"  {p.name}: {p.stat().st_size // 1024} KB -> {dst.name}: "
              f"{dst.stat().st_size // 1024} KB")
        p.unlink()
        done[p.relative_to(ROOT).as_posix()] = dst.relative_to(ROOT).as_posix()

    def fn(el):
        if el.get("t") == "Image":
            target = el["c"][2]
            key = Path(target[0]).as_posix()
            if key in done:
                target[0] = done[key]
    if done:
        walk(blocks, fn)


def rel(path: Path, start: Path) -> str:
    return os.path.relpath(path, start)


def figures_to_md_in_html(blocks):
    """pandoc Figure -> <figure markdown> with a normal Markdown image and a
    <figcaption>, so MkDocs validates and rewrites the image path."""
    out = []
    for b in blocks:
        if b.get("t") == "Figure":
            _attr, caption, body = b["c"]
            cap_blocks = caption[1] or []
            out.append({"t": "RawBlock", "c": ["html", '<figure markdown="1">']})
            out.extend(figures_to_md_in_html(body))
            if cap_blocks:
                inl = []
                for cb in cap_blocks:
                    inl.extend(cb.get("c", []))
                out.append({"t": "RawBlock", "c": ["html", '<figcaption markdown="span">']})
                out.append({"t": "Plain", "c": inl})
                out.append({"t": "RawBlock", "c": ["html", "</figcaption>"]})
            out.append({"t": "RawBlock", "c": ["html", "</figure>"]})
        else:
            c = b.get("c")
            if b.get("t") in ("BlockQuote", "Div") and isinstance(c, list):
                if b["t"] == "BlockQuote":
                    b["c"] = figures_to_md_in_html(c)
                else:
                    b["c"][1] = figures_to_md_in_html(c[1])
            out.append(b)
    return out


def split_sections(blocks, level: int):
    """Return (preamble_blocks, [(title, blocks), ...])."""
    preamble, sections = [], []
    for b in blocks:
        if b.get("t") == "Header" and b["c"][0] == level:
            sections.append([stringify(b["c"][2]).strip(), [b]])
        elif sections:
            sections[-1][1].append(b)
        else:
            preamble.append(b)
    # Promote headings so every page starts at H1 when splitting deeper.
    if level > 1:
        for _t, bl in sections:
            for b in bl:
                if b.get("t") == "Header":
                    b["c"][0] = max(1, b["c"][0] - (level - 1))
    return preamble, [(t, bl) for t, bl in sections]


def resolve_internal_links(preamble, sections, filenames):
    """Point '#id' links at the page and heading that contain the target.
    Ids on spans/bookmarks are mapped to their nearest preceding heading.
    Ids that are never linked to are dropped so headings get MkDocs slugs."""
    owner = {}                # id -> (page index or None for index.md, heading id)

    def index_ids(blocks, page):
        current = None
        for b in blocks:
            if b.get("t") == "Header":
                current = b["c"][1][0] or None
                if current:
                    owner[current] = (page, current)

            def fn(el, page=page):
                if el.get("t") in ("Span", "Div", "Header") and isinstance(el.get("c"), list):
                    ident = el["c"][0][0] if el["t"] != "Header" else el["c"][1][0]
                    if ident and ident not in owner:
                        owner[ident] = (page, current)
            walk(b, fn)

    index_ids(preamble, None)
    for i, (_t, bl) in enumerate(sections):
        index_ids(bl, i)

    used = set()

    def retarget(blocks, page):
        def fn(el):
            if el.get("t") != "Link":
                return
            url = el["c"][2][0]
            if not url.startswith("#"):
                return
            tgt = owner.get(url[1:])
            if not tgt:
                return
            tpage, anchor = tgt
            if anchor:
                used.add(anchor)
            here = "index.md" if page is None else filenames[page]
            there = "index.md" if tpage is None else filenames[tpage]
            frag = f"#{anchor}" if anchor else ""
            el["c"][2][0] = frag if (there == here and frag) else f"{there}{frag}"
        walk(blocks, fn)

    retarget(preamble, None)
    for i, (_t, bl) in enumerate(sections):
        retarget(bl, i)

    # Drop unused ids on headings / spans (Google Docs adds many bookmarks).
    def strip_ids(el):
        if el.get("t") == "Header":
            if el["c"][1][0] not in used:
                el["c"][1][0] = ""
        elif el.get("t") in ("Span", "Div") and isinstance(el.get("c"), list):
            el["c"][0][0] = ""
    walk(preamble, strip_ids)
    for _t, bl in sections:
        walk(bl, strip_ids)


SUB_LEVEL = 2     # headings at this level inside a section get their own page


def split_subpages(blocks):
    """(intro_blocks, [(title, blocks), ...]) of one section, split at its
    SUB_LEVEL headings. No subsections: (blocks, [])."""
    intro, subs = [], []
    for b in blocks:
        if b.get("t") == "Header" and b["c"][0] == SUB_LEVEL:
            subs.append((stringify(b["c"][2]).strip(), [b]))
        elif subs:
            subs[-1][1].append(b)
        else:
            intro.append(b)
    return intro, subs


def plan_pages(sections, stems):
    """Page layout of every section: a list of dicts with the page file
    (relative to docs/guideline/), its title, whether it is a subsection page,
    and the titles of its headings (the page's own heading first)."""
    pages = []
    for (title, bl), stem in zip(sections, stems):
        intro, subs = split_subpages(bl)
        if not subs:
            pages.append([{"file": f"{stem}.md", "title": title, "sub": False,
                           "headings": [stringify(b["c"][2]).strip() for b in bl
                                        if b.get("t") == "Header"]}])
            continue
        sec = [{"file": f"{stem}/index.md", "title": title, "sub": False,
                "headings": [stringify(b["c"][2]).strip() for b in intro
                             if b.get("t") == "Header"]}]
        seen = {"index"}
        for st, sbl in subs:
            name = slugify(st)
            while name in seen:
                name += "-x"
            seen.add(name)
            sec.append({"file": f"{stem}/{name}.md", "title": st, "sub": True,
                        "headings": [stringify(b["c"][2]).strip() for b in sbl
                                     if b.get("t") == "Header"]})
        pages.append(sec)
    return pages


def page_blocks(blocks):
    """The block lists of a section's pages, in plan_pages() order."""
    intro, subs = split_subpages(blocks)
    return [intro] + [sbl for _t, sbl in subs]


def anchor_pages(sections, pages):
    """Heading id -> (page file, keep the fragment?). A link to a heading that
    now starts its own page goes to the page without a fragment."""
    out = {}
    for (_t, bl), sec_pages in zip(sections, pages):
        for pg, pbl in zip(sec_pages, page_blocks(bl)):
            for n, b in enumerate(pbl):
                if b.get("t") == "Header" and b["c"][1][0]:
                    out[b["c"][1][0]] = (pg["file"], n > 0)
    return out


URL_SCHEME_RE = re.compile(r"^([a-z][a-z0-9+.-]*:|/)", re.I)


def guide_target(url, own_file, anchors):
    """A link made by resolve_internal_links ("page.md#id", "#id"), read from
    the section page `own_file`, as (page file, fragment) in the final layout.
    Returns None for links that are not internal to the guideline."""
    if not url or URL_SCHEME_RE.match(url):
        return None
    path, _, frag = url.partition("#")
    if path and not path.endswith(".md"):
        return None
    if frag in anchors:
        f, keep = anchors[frag]
        return f, (frag if keep else "")
    return path or own_file, frag


def retarget_page_links(blocks, here, own_file, anchors):
    """Point internal links of a page written at docs/guideline/<here>."""
    def fn(el):
        if el.get("t") != "Link":
            return
        t = guide_target(el["c"][2][0], own_file, anchors)
        if t is None:
            return
        f, frag = t
        if f == here:
            el["c"][2][0] = f"#{frag}" if frag else posixpath.basename(f)
        else:
            rel_f = posixpath.relpath(f, posixpath.dirname(here) or ".")
            el["c"][2][0] = rel_f + (f"#{frag}" if frag else "")
    walk(blocks, fn)


def shift_up(blocks, by: int = 1) -> None:
    for b in blocks:
        if b.get("t") == "Header":
            b["c"][0] = max(1, b["c"][0] - by)


def to_markdown(blocks, meta_api) -> str:
    doc = {"pandoc-api-version": meta_api, "meta": {}, "blocks": blocks}
    md = pandoc(["-f", "json", "-t", WRITER, "--wrap=none"], stdin=json.dumps(doc))
    # Spans/Divs left without ids render as bare <span>/<div>: unwrap them.
    md = re.sub(r"</?span>", "", md)
    md = re.sub(r"^</?div>\s*$\n?", "", md, flags=re.M)
    # Fixed column widths from the Word layout squeeze HTML tables; let the
    # site's CSS size them instead.
    md = re.sub(r"<colgroup>.*?</colgroup>\s*", "", md, flags=re.S)
    md = re.sub(r'<table style="[^"]*">', "<table>", md)
    return md.strip() + "\n"


# --------------------------------------------------------------------------- #
# Regenerating nav, overview page and issue template
# --------------------------------------------------------------------------- #
def replace_between(text: str, begin: str, end: str, new_body: str) -> str:
    pat = re.compile(rf"(^[ \t]*#\s*{re.escape(begin)}.*?$\n)(.*?)(^[ \t]*#\s*{re.escape(end)})",
                     re.S | re.M)
    if not pat.search(text):
        sys.exit(f"Marker '# {begin}' … '# {end}' not found.")
    return pat.sub(lambda m: m.group(1) + new_body + m.group(3), text, count=1)


ANNEX_RE = re.compile(r"^(annex|appendix)\b", re.I)
NUMBERED_RE = re.compile(r"^\d+(\.\d+)*\.?\s")
# Front matter the Doc leaves unnumbered, so that "Section 3" and "(3.3)" in
# its text mean the same section on the site.
UNNUMBERED_RE = re.compile(r"^(executive summary|summary|abstract|foreword|preface)$", re.I)


def nav_labels(titles):
    """Menu labels: main sections get "1. ", "2. ", … (unless the Doc already
    numbers them), counting as the Doc does, so front matter such as the
    Executive Summary stays unnumbered; annexes keep their own letters
    ("Annex A: …")."""
    labels, n = [], 0
    for t in titles:
        if ANNEX_RE.match(t) or NUMBERED_RE.match(t) or UNNUMBERED_RE.match(t.strip()):
            labels.append(t)
        else:
            n += 1
            labels.append(f"{n}. {t}")
    return labels


def nav_entry(title, sec_pages, indent):
    pad = " " * indent
    q = lambda s: json.dumps(s, ensure_ascii=False)
    if len(sec_pages) == 1:
        return f"{pad}- {q(title)}: guideline/{sec_pages[0]['file']}\n"
    out = f"{pad}- {q(title)}:\n{pad}    - guideline/{sec_pages[0]['file']}\n"
    for pg in sec_pages[1:]:
        out += f"{pad}    - {q(pg['title'])}: guideline/{pg['file']}\n"
    return out


def update_nav(pages, titles):
    """The "Table of contents" of the Guideline tab: section titles without
    numbers, subsections nested under their section, annexes in one group."""
    body, annexes = "", ""
    for t, sec_pages in zip(titles, pages):
        if ANNEX_RE.match(t):
            annexes += nav_entry(t, sec_pages, 14)
        else:
            body += nav_entry(t, sec_pages, 10)
    if annexes:
        body += "          - Annexes:\n" + annexes
    MKDOCS_YML.write_text(replace_between(MKDOCS_YML.read_text(encoding="utf-8"),
                                          "BEGIN guideline-nav", "END guideline-nav", body),
                          encoding="utf-8")


def update_issue_template(titles):
    if not ISSUE_TEMPLATE.exists():
        return
    body = "".join(f"        - {json.dumps(t, ensure_ascii=False)}\n" for t in titles)
    body += '        - "Other / whole guideline"\n'
    ISSUE_TEMPLATE.write_text(replace_between(ISSUE_TEMPLATE.read_text(encoding="utf-8"),
                                              "BEGIN sections", "END sections", body),
                              encoding="utf-8")


def write_overview(preamble_md: str, titles, filenames, doc_title: str):
    lines = [
        GUIDE_FRONT_MATTER.rstrip("\n"),
        "",
        f"# {doc_title or 'About this guideline'}",
        "",
        # Text before the first heading of the Doc; compared word for word
        # with the docx by scripts/check_guideline.py.
        "<!-- BEGIN docx-preamble -->",
        "",
    ]
    if preamble_md.strip():
        lines += [preamble_md.strip(), ""]
    lines += ["<!-- END docx-preamble -->", ""]
    lines += [
        'Read the guideline section by section, or '
        'download the official document as '
        '<a href="../downloads/proteus-rai-guideline.docx" download>Word (.docx)</a> or '
        '<a href="../pdf/proteus-rai-guideline.pdf" download>PDF</a>.',
        "",
    ]
    entries = list(zip(nav_labels(titles), titles, filenames))
    main = [(lab, f) for lab, t, f in entries if not ANNEX_RE.match(t)]
    annexes = [(lab, f) for lab, t, f in entries if ANNEX_RE.match(t)]
    def section_list(items):    # labels carry their own numbers: no bullets
        return (['<div class="px-section-list" markdown>', ""]
                + [f"- [{lab}]({f})" for lab, f in items] + ["", "</div>"])
    lines += ["## Main sections", ""] + section_list(main)
    if annexes:
        lines += ["", "## Annexes", ""] + section_list(annexes)
    (GUIDE / "index.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------- #
# Pipeline (used by scripts/build_from_docx.py)
# --------------------------------------------------------------------------- #
GENERATED_FRONT_MATTER = (
    "---\n"
    "# Generated from the docx in source/ by scripts/build_from_docx.py.\n"
    "# Do not edit: change the Google Doc and re-export instead.\n"
    "generated: true\n"
    "---\n\n")
# Guideline pages: the Table of contents on the left is the only navigation.
GUIDE_FRONT_MATTER = GENERATED_FRONT_MATTER.replace(
    "generated: true\n", "generated: true\nhide:\n  - toc\n")


def pick_source(src=None) -> Path:
    """The export to convert: an explicit path, or the single .docx/.odt/.md
    in source/ (README files ignored). Several candidates is an error, because
    file times are not reliable after a git checkout (e.g. in CI)."""
    if src is not None:
        return Path(src).resolve()
    cands = [p for p in SOURCE.glob("*")
             if p.suffix.lower() in (".docx", ".md", ".odt")
             and not p.name.lower().startswith("readme") and not p.name.startswith("~$")]
    if not cands:
        sys.exit("No .docx, .odt or .md export in source/ – nothing to convert.")
    if len(cands) > 1:
        sys.exit("Several exports in source/ (" + ", ".join(sorted(p.name for p in cands))
                 + "). Keep only the current one, or pass its path explicitly.")
    return cands[0].resolve()


class Parsed:
    """The export split into sections, with links resolved and media extracted.
    Block lists still carry repo-relative image paths and guideline-relative
    links; write_guideline() makes the image paths page-relative."""
    def __init__(self, src, api, doc_title, preamble, sections, pages, anchors):
        self.src, self.api, self.doc_title = src, api, doc_title
        self.preamble, self.sections = preamble, sections
        self.pages, self.anchors = pages, anchors
        # Each section's main page (its index.md when it has subsections).
        self.filenames = [p[0]["file"] for p in pages]
        self.titles = [t for t, _ in sections]
        self.labels = nav_labels(self.titles)


def parse(src: Path, level: int = 1, keep_quotes: bool = False) -> Parsed:
    if MEDIA.exists():
        shutil.rmtree(MEDIA)
    reader = ["--track-changes=accept"] if src.suffix.lower() == ".docx" else []
    if src.suffix.lower() == ".md":
        reader += ["-f", "markdown", f"--resource-path={src.parent}"]
    # Run from the repo root so extracted image paths are repo-relative.
    ast = json.loads(pandoc([str(src), "-t", "json", *reader,
                             f"--extract-media={MEDIA.relative_to(ROOT).as_posix()}"],
                            cwd=ROOT))
    api = ast["pandoc-api-version"]
    doc_title = stringify(ast.get("meta", {}).get("title", {}).get("c", [])).strip()

    blocks = ast["blocks"]
    if not keep_quotes:
        blocks = unwrap_quotes(blocks)
    blocks = drop_doc_toc(blocks)
    optimize_media(blocks)
    blocks = figures_to_md_in_html(blocks)
    preamble, sections = split_sections(blocks, level)
    if not sections:
        sys.exit(f"No level-{level} headings found. Use Heading {level} "
                 "for top-level sections in the Google Doc, or pass --level.")

    stems, seen = [], set()
    for i, (t, _bl) in enumerate(sections, 1):
        name = f"{i:02d}-{slugify(t)}"
        while name in seen:
            name += "-x"
        seen.add(name)
        stems.append(name)
    pages = plan_pages(sections, stems)

    resolve_internal_links(preamble, sections, [p[0]["file"] for p in pages])
    return Parsed(src, api, doc_title, preamble, sections, pages,
                  anchor_pages(sections, pages))


def subpage_links(sec_pages) -> str:
    """Link cards from a section's index page to its subsection pages. The old
    in-page anchor goes along so extra.js can forward links like
    "section/#transparency" to the subsection page."""
    items = "\n".join(
        f'- [{pg["title"]}]({posixpath.basename(pg["file"])})'
        f'{{ data-px-anchor="{toc_slug(pg["title"])}" }}'
        for pg in sec_pages[1:])
    return ("<!-- BEGIN subpage-links (generated: not in the docx) -->\n\n"
            '<nav class="px-subpages" aria-label="Subsections" markdown>\n\n'
            '<p class="px-subpages__title">In this section</p>\n\n'
            f"{items}\n\n</nav>\n\n<!-- END subpage-links -->\n")


def write_guideline(doc: Parsed) -> None:
    """Write docs/guideline/*.md, the nav block and the issue-template list."""
    for old in GUIDE.glob("[0-9][0-9]-*"):
        shutil.rmtree(old) if old.is_dir() else old.unlink()
    GUIDE.mkdir(parents=True, exist_ok=True)
    retarget_page_links(doc.preamble, "index.md", "index.md", doc.anchors)
    fix_images(doc.preamble, GUIDE)
    for (title, bl), sec_pages in zip(doc.sections, doc.pages):
        own = sec_pages[0]["file"]
        for pg, pbl in zip(sec_pages, page_blocks(bl)):
            pbl = json.loads(json.dumps(pbl))            # deep copy
            path = GUIDE / pg["file"]
            path.parent.mkdir(parents=True, exist_ok=True)
            retarget_page_links(pbl, pg["file"], own, doc.anchors)
            fix_images(pbl, path.parent)
            if pg["sub"]:
                shift_up(pbl)
            md = to_markdown(pbl, doc.api)
            if not pg["sub"] and len(sec_pages) > 1:
                md += "\n" + subpage_links(sec_pages)
            path.write_text(GUIDE_FRONT_MATTER + md, encoding="utf-8")
        extra = f", {len(sec_pages) - 1} subsection pages" if len(sec_pages) > 1 else ""
        print(f"  docs/guideline/{own}  ({title}{extra})")
    write_overview(to_markdown(doc.preamble, doc.api) if doc.preamble else "",
                   doc.titles, doc.filenames, doc.doc_title)
    update_nav(doc.pages, doc.titles)
    update_issue_template(doc.titles)


def main() -> None:
    # Kept for backwards compatibility: the full build (guideline pages plus
    # the At a glance page and Quick tools) is scripts/build_from_docx.py.
    import build_from_docx
    build_from_docx.main()


if __name__ == "__main__":
    main()
