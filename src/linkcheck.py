"""Every ](path#anchor) in every .md must resolve. Usage: python3 -I src/linkcheck.py [ROOT]. Exit 1 on any bad link."""
import re,sys,glob,os
root=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
bad=0; slugs={}
def anchors(path):
    if path in slugs: return slugs[path]
    a=set()
    for l in open(path,encoding="utf-8").read().splitlines():
        m=re.match(r"^#{1,6}\s+(.*)",l)
        if m:
            s=re.sub(r"[`*\[\]]","",m.group(1)).strip().lower()
            s=re.sub(r"[^\w\- ]","",s).replace(" ","-"); a.add(s)
        for m in re.finditer(r'<a id="([^"]+)"',l): a.add(m.group(1))
    slugs[path]=a; return a
for f in glob.glob(root+"/**/*.md",recursive=True):
    if "/docs/removed-text/" in f: continue
    for m in re.finditer(r"\]\(([^)\s]+)\)",open(f,encoding="utf-8").read()):
        u=m.group(1)
        if u.startswith(("http","mailto")): continue
        pth,_,fr=u.partition("#")
        tgt=os.path.normpath(os.path.join(os.path.dirname(f),pth)) if pth else f
        if not os.path.exists(tgt): bad+=1; print("MISSING FILE",f[len(root):],u); continue
        if fr and tgt.endswith(".md") and fr not in anchors(tgt): bad+=1; print("MISSING ANCHOR",f[len(root):],u)
print("bad links:",bad)
sys.exit(1 if bad else 0)
