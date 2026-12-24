#!/usr/bin/env python3
"""Build resume PDFs from the Markdown sources in this folder.
Pipeline: Markdown (subset) -> styled HTML -> LibreOffice ODT -> patch page
to US Letter -> LibreOffice PDF. Single column, embedded font, selectable
text for ATS parsing. Contact details are filled from verified identity data.
Usage: python3 build_pdfs.py
"""
import html, pathlib, re, shutil, subprocess, sys, tempfile, zipfile

HERE = pathlib.Path(__file__).resolve().parent
TITLES = {
    "resume-junior-ai-automation-specialist": "Mehdi Ghaemi - Junior AI Automation Specialist",
    "resume-ai-operations-bot-operations": "Mehdi Ghaemi - Junior AI Operations / Bot Operations",
    "resume-owesa-junior-ai-automation-engineer": "Mehdi Ghaemi - Junior AI Automation Engineer",
}
CSS = """
body, p, li, h1, h2, b { font-family: "Liberation Sans", sans-serif; }
body { font-size: 10.5pt; line-height: 1.22; color: #111; }
h1 { font-size: 19pt; margin: 0 0 3pt 0; }
h2 { font-size: 11.5pt; text-transform: uppercase; border-bottom: 1pt solid #555;
     margin: 13pt 0 5pt 0; padding-bottom: 2pt; }
p { margin: 3pt 0; }
ul { margin: 3pt 0 6pt 0; padding-left: 15pt; }
li { margin-bottom: 2.5pt; }
.title { font-size: 11pt; }
.contact { font-size: 10pt; }
"""

def inline(text):
    text = html.escape(text)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)

def md_to_html(md, title):
    out, para, in_list = [], [], False
    def flush_para():
        if para:
            joined = " ".join(para)
            cls = ' class="title"' if joined.startswith("**") and len(out) < 3 else ""
            if "|" in joined and ("@" in joined or ("[" in joined and "]" in joined)):
                cls = ' class="contact"'
            out.append(f"<p{cls}>{inline(joined)}</p>")
            para.clear()
    def close_list():
        nonlocal in_list
        if in_list:
            out.append("</ul>"); in_list = False
    for raw in md.splitlines():
        line = raw.rstrip()
        if line.startswith("# "):
            flush_para(); close_list()
            out.append(f"<h1>{inline(line[2:])}</h1>")
        elif line.startswith("## "):
            flush_para(); close_list()
            out.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.startswith("- "):
            flush_para()
            if not in_list:
                out.append("<ul>"); in_list = True
            out.append(f"<li>{inline(line[2:])}</li>")
        elif line.startswith("  ") and in_list and out and out[-1].startswith("<li>"):
            out[-1] = out[-1][:-5] + " " + inline(line.strip()) + "</li>"
        elif not line.strip():
            flush_para(); close_list()
        else:
            para.append(line.strip())
    flush_para(); close_list()
    return ("<html><head><meta charset=\"utf-8\">"
            f"<title>{html.escape(title)}</title>"
            "<meta name=\"author\" content=\"Mehdi Ghaemi\">"
            f"<style>{CSS}</style></head><body>" + "\n".join(out) + "</body></html>")

def patch_letter(odt_path):
    """Set page size to US Letter in the ODT page layout."""
    tmp = odt_path.with_suffix(".tmp.odt")
    with zipfile.ZipFile(odt_path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "styles.xml":
                s = data.decode("utf-8")
                s = re.sub(r'fo:page-width="[^"]*"', 'fo:page-width="21.59cm"', s)
                s = re.sub(r'fo:page-height="[^"]*"', 'fo:page-height="27.94cm"', s)
                data = s.encode("utf-8")
            zout.writestr(item, data)
    tmp.replace(odt_path)

def build(stem):
    md = (HERE / f"{stem}.md").read_text()
    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td)
        (td / f"{stem}.html").write_text(md_to_html(md, TITLES[stem]))
        subprocess.run(["libreoffice", "--headless", "--convert-to", "odt",
                        "--outdir", str(td), str(td / f"{stem}.html")],
                       check=True, capture_output=True, timeout=120)
        patch_letter(td / f"{stem}.odt")
        subprocess.run(["libreoffice", "--headless", "--convert-to", "pdf",
                        "--outdir", str(td), str(td / f"{stem}.odt")],
                       check=True, capture_output=True, timeout=120)
        shutil.copy(td / f"{stem}.pdf", HERE / f"{stem}.pdf")
    print("built", stem + ".pdf")

if __name__ == "__main__":
    for stem in TITLES:
        build(stem)
