from pathlib import Path
import html,re
s=Path("MANUSCRIPT.md").read_text(encoding="utf-8")
def inline(t):
    t=html.escape(t)
    t=re.sub(r"\[([^\]]+)\]\((https://[^)]+)\)",r'<a href="\2">\1</a>',t)
    return re.sub(r"\*\*([^*]+)\*\*",r"<strong>\1</strong>",t)
out=[]
for block in s.strip().split("\n\n"):
    lines=block.splitlines()
    if lines[0].startswith("#"):
        depth=len(lines[0].split()[0]); out.append(f"<h{depth}>{inline(lines[0][depth+1:])}</h{depth}>")
        lines=lines[1:]
    if lines: out.append("<p>"+inline("\n".join(lines))+"</p>")
page='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="canonical" href="https://noodle1122.github.io/ami-011-four-cycle-coupling/"><title>AMI-011 — Simultaneous maximal coupling on the four-cycle</title>
<meta name="description" content="Five exact inequalities, constructive coupling, and a certified 11/9 distortion example.">
<style>body{max-width:75ch;margin:2rem auto;padding:0 1rem;font:1.05rem/1.65 system-ui;color:#172032}h1,h2{line-height:1.2}p{overflow-wrap:anywhere}</style>
<script>window.MathJax={tex:{inlineMath:[['$','$']],displayMath:[['$$','$$']]}};</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
<main><nav><a href="paper.pdf">Paper PDF</a> · <a href="paper.tex">LaTeX source</a> · <a href="SUMMARY-ZH.md">中文摘要</a></nav>'''+ "\n".join(out)+"</main></html>\n"
Path("index.html").write_text(page,encoding="utf-8")