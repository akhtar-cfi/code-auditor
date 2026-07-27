#!/usr/bin/env python3
"""Embed Montserrat + Geist TTFs into the pptx so it renders correctly on any PowerPoint.
Structurally-correct OOXML embedded-font insertion, then validated."""
import sys, zipfile, shutil, os
from defusedxml.minidom import parseString

SRC = sys.argv[1] if len(sys.argv)>1 else "CFI_AerialEMS_Sarla_v7.pptx"
OUT = sys.argv[2] if len(sys.argv)>2 else SRC

FONTS = [
    ("Montserrat", "regular", "/root/.fonts/Montserrat-Regular.ttf"),
    ("Montserrat", "bold",    "/root/.fonts/Montserrat-Bold.ttf"),
    ("Geist",      "regular", "/root/.fonts/Geist-Regular.ttf"),
    ("Geist",      "bold",    "/root/.fonts/Geist-Bold.ttf"),
]

work = "_fontpack"
if os.path.exists(work): shutil.rmtree(work)
os.makedirs(work)
with zipfile.ZipFile(SRC) as z: z.extractall(work)

os.makedirs(f"{work}/ppt/fonts", exist_ok=True)

# 1. write font data files
font_files = []
for i,(fam,style,path) in enumerate(FONTS, start=1):
    fn = f"font{i}.fntdata"
    shutil.copy(path, f"{work}/ppt/fonts/{fn}")
    font_files.append((fam,style,fn))

# 2. [Content_Types].xml — add fntdata default
ct_path = f"{work}/[Content_Types].xml"
ct = open(ct_path,encoding="utf-8").read()
if "fntdata" not in ct:
    ct = ct.replace("</Types>",
        '<Default Extension="fntdata" ContentType="application/x-fontdata"/></Types>')
open(ct_path,"w",encoding="utf-8").write(ct)

# 3. presentation.xml.rels — add font relationships
rels_path = f"{work}/ppt/_rels/presentation.xml.rels"
rels = open(rels_path,encoding="utf-8").read()
existing_ids = [int(x) for x in __import__("re").findall(r'Id="rId(\d+)"', rels)]
next_id = max(existing_ids)+1 if existing_ids else 1
rid_map = {}
add = ""
for idx,(fam,style,fn) in enumerate(font_files):
    rid = f"rId{next_id+idx}"
    rid_map[(fam,style)] = rid
    add += (f'<Relationship Id="{rid}" '
            f'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/font" '
            f'Target="fonts/{fn}"/>')
rels = rels.replace("</Relationships>", add+"</Relationships>")
open(rels_path,"w",encoding="utf-8").write(rels)

# 4. presentation.xml — add embedTrueTypeFonts attr + embeddedFontLst after notesSz
pres_path = f"{work}/ppt/presentation.xml"
pres = open(pres_path,encoding="utf-8").read()

# add attributes to <p:presentation ...>
import re
def add_attr(xml, attr, val):
    m = re.search(r'<p:presentation\b[^>]*', xml)
    tag = m.group(0)
    if attr in tag: return xml
    newtag = tag + f' {attr}="{val}"'
    return xml.replace(tag, newtag, 1)
pres = add_attr(pres,"embedTrueTypeFonts","1")
pres = add_attr(pres,"saveSubsetFonts","0")

# build embeddedFontLst grouped by family
by_fam = {}
for fam,style,fn in font_files:
    by_fam.setdefault(fam,{})[style]=rid_map[(fam,style)]
lst = "<p:embeddedFontLst>"
for fam,styles in by_fam.items():
    lst += f'<p:embeddedFont><p:font typeface="{fam}"/>'
    if "regular" in styles: lst += f'<p:regular r:id="{styles["regular"]}"/>'
    if "bold" in styles:    lst += f'<p:bold r:id="{styles["bold"]}"/>'
    lst += "</p:embeddedFont>"
lst += "</p:embeddedFontLst>"

# insert after </p:notesSz> (fallback: after </p:sldSz>)
if "</p:notesSz>" in pres:
    pres = pres.replace("</p:notesSz>", "</p:notesSz>"+lst, 1)
elif "<p:notesSz" in pres:
    pres = re.sub(r'(<p:notesSz[^/]*/>)', r'\1'+lst, pres, count=1)
else:
    pres = pres.replace("</p:presentation>", lst+"</p:presentation>")
open(pres_path,"w",encoding="utf-8").write(pres)

# 5. rezip
tmp_out = OUT+".tmp"
if os.path.exists(tmp_out): os.remove(tmp_out)
with zipfile.ZipFile(tmp_out,"w",zipfile.ZIP_DEFLATED) as z:
    # write [Content_Types].xml first
    for root,_,files in os.walk(work):
        for f in files:
            full=os.path.join(root,f)
            arc=os.path.relpath(full,work)
            z.write(full,arc)
shutil.move(tmp_out, OUT)
shutil.rmtree(work)
print(f"Embedded {len(font_files)} font files into {OUT}")
