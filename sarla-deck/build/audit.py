#!/usr/bin/env python3
"""Metric-based QA: geometry bounds + real text-fit measurement using shipped fonts.
Runs after build_deck.build() populates helpers.AUDIT."""
import importlib
from PIL import ImageFont

DPI = 96.0
SLIDE_W_IN = 13.333
SLIDE_H_IN = 7.5
BOTTOM_SAFE = 6.92     # nothing (except footer band) should extend past this
RIGHT_SAFE = 12.70
LEFT_SAFE = 0.55
FOOTER_Y = 7.08        # footer text lives ~7.12; allow band 7.0-7.35

FONT_FILES = {
    ("Montserrat", False): "/root/.fonts/Montserrat-Regular.ttf",
    ("Montserrat", True):  "/root/.fonts/Montserrat-Bold.ttf",
    ("Geist", False):      "/root/.fonts/Geist-Regular.ttf",
    ("Geist", True):       "/root/.fonts/Geist-Bold.ttf",
}
_cache = {}
def _font(name, bold, size_pt):
    key=(name,bool(bold),round(size_pt,1))
    if key in _cache: return _cache[key]
    path = FONT_FILES.get((name,bool(bold))) or FONT_FILES[("Geist",False)]
    px = int(round(size_pt * DPI/72.0))
    f = ImageFont.truetype(path, px)
    _cache[key]=f; return f

def text_width_in(s, name, bold, size_pt, tracking_pt=0):
    f=_font(name,bold,size_pt)
    if not s: return 0.0
    w = f.getlength(s)
    # tracking: PowerPoint 'spc' is in points, applied per character
    if tracking_pt:
        w += tracking_pt * DPI/72.0 * max(0,len(s)-0)
    return w / DPI

def wrap_lines(text, box_w_in, name, bold, size_pt, tracking_pt=0):
    """Greedy word-wrap; returns total line count across explicit \n paragraphs."""
    total=0
    for para in text.split("\n"):
        words=para.split(" ")
        if not words: total+=1; continue
        cur=""
        lines=0
        for wd in words:
            trial = wd if not cur else cur+" "+wd
            if text_width_in(trial,name,bold,size_pt,tracking_pt) <= box_w_in or not cur:
                cur=trial
            else:
                lines+=1; cur=wd
        lines+=1
        total+=lines
    return total

def run():
    import helpers
    A = helpers.AUDIT
    issues=[]
    for r in A:
        sl=r["slide"]; x,y,w,h=r["x"],r["y"],r["w"],r["h"]
        # bounds
        if r["kind"] in ("rect","text"):
            bottom=y+h; right=x+w
            # ignore full-bleed background rects and brand panels sized to slide
            is_bg = (w>=SLIDE_W_IN-0.02 and h>=SLIDE_H_IN-0.02)
            # whitelist: right-aligned footer page-number box; brand-band region on slide 1/15
            is_right = 'RIGHT' in str(r.get('align',''))
            on_band = (sl in (1,) and x>9.5) or (sl==15 and x>8.0)
            if not is_bg and not on_band:
                if r["kind"]=="rect" and bottom>BOTTOM_SAFE+0.02:
                    issues.append((sl,"RECT past bottom-safe", f"y+h={bottom:.2f} > {BOTTOM_SAFE}", r))
                if right>RIGHT_SAFE+0.03 and w<SLIDE_W_IN-1 and not is_right:
                    issues.append((sl,"past right-safe", f"x+w={right:.2f} > {RIGHT_SAFE}", r))
                if x<LEFT_SAFE-0.02 and x>0.05:
                    issues.append((sl,"left of margin", f"x={x:.2f}", r))
        # text fit
        if r["kind"]=="text" and r.get("text","").strip():
            txt=r["text"]; name=r["font"]; bold=r.get("bold",False); size=r["size"]; trk=r.get("tracking",0)
            # single explicit line width vs box (for short labels)
            nlines = wrap_lines(txt, w, name, bold, size, trk)
            line_h_in = size*1.2*r.get("ls",1.3)/72.0
            need_h = nlines*line_h_in
            # allow textboxes to be taller than needed; flag if needed exceeds box height by margin
            # boxes are often given generous h; only flag when clearly overflowing AND near an edge/next block
            if need_h > h+0.06 and h < 3.0:
                issues.append((sl,"TEXT may overflow height", f"lines={nlines} needH={need_h:.2f} > boxH={h:.2f}  «{txt[:42]}»", r))
            # bottom collision for text: where does text actually end (top-anchored)
            if r.get("align") is not None:
                text_bottom = y+min(need_h,h)
                if 'MIDDLE' not in str(r.get('anchor','')) and text_bottom>BOTTOM_SAFE+0.05 and y<FOOTER_Y-0.05 and size>=9:
                    # exclude footer-sized text
                    if not (size<=9 and y>=7.0):
                        issues.append((sl,"TEXT crosses bottom-safe", f"y={y:.2f} +need={need_h:.2f} -> {text_bottom:.2f} «{txt[:34]}»", r))
            # very long single word past right
            if x+w>RIGHT_SAFE+0.02 and 'RIGHT' not in str(r.get('align','')):
                pass
    # report
    from collections import defaultdict
    bys=defaultdict(list)
    for sl,kind,detail,r in issues: bys[sl].append((kind,detail))
    print(f"AUDIT: {len(helpers.AUDIT)} elements, {len(issues)} potential issues\n")
    if not issues:
        print("No geometry/text-fit issues detected.")
    for sl in sorted(bys):
        print(f"--- Slide {sl} ---")
        for kind,detail in bys[sl]:
            print(f"  [{kind}] {detail}")
    return issues

if __name__=="__main__":
    import build_deck
    build_deck.build()
    run()
