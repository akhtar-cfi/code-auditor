import os, cairosvg
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from PIL import Image

# ---- Design tokens (CFI design system, Section 14.2) ----
BRAND      = RGBColor(0x4A,0x35,0xFF)
BRAND_LITE = RGBColor(0xF3,0xF1,0xFF)
WHITE      = RGBColor(0xFF,0xFF,0xFF)
DARK       = RGBColor(0x1A,0x1C,0x1C)
MUTED      = RGBColor(0x77,0x75,0x89)
BORDER     = RGBColor(0xED,0xEE,0xF2)
SUCCESS    = RGBColor(0x00,0xAA,0x44)
WARNING    = RGBColor(0xF5,0x7C,0x00)
DANGER     = RGBColor(0xF1,0x00,0x15)
LAV        = RGBColor(0xC8,0xC0,0xFF)
LAV_DK     = RGBColor(0x6A,0x55,0xFF)
INK_CARD   = RGBColor(0xFA,0xFA,0xFC)   # near-white card fill for subtle contrast

HEAD = "Montserrat"
BODY = "Geist"

SLIDE_W = Inches(13.333); SLIDE_H = Inches(7.5)
M_L = Inches(0.7); M_R = Inches(0.7)
CONTENT_W = SLIDE_W - M_L - M_R

ICON_DIR = "node_modules/lucide-static/icons"; ICON_CACHE = "icon_cache"
os.makedirs(ICON_CACHE, exist_ok=True)

# ---- QA instrumentation ----
AUDIT = []          # list of dicts: {slide, kind, x,y,w,h, text, font, size, multiline}
_CUR_SLIDE = [0]
def _new_slide_mark(): _CUR_SLIDE[0]+=1
def _rec(kind,x,y,w,h,**extra):
    d=dict(kind=kind, slide=_CUR_SLIDE[0], x=float(Emu(int(x)).inches), y=float(Emu(int(y)).inches),
           w=float(Emu(int(w)).inches), h=float(Emu(int(h)).inches))
    d.update(extra); AUDIT.append(d)

def icon_png(name, hexcolor, px=256, sw=2.0):
    key = f"{name}_{hexcolor}_{px}_{sw}".replace('#','')
    out = os.path.join(ICON_CACHE, key+".png")
    if os.path.exists(out): return out
    svg = open(os.path.join(ICON_DIR, name+".svg")).read()
    svg = svg.replace('stroke="currentColor"', f'stroke="{hexcolor}"')
    svg = svg.replace('stroke-width="2"', f'stroke-width="{sw}"')
    cairosvg.svg2png(bytestring=svg.encode(), write_to=out, output_width=px, output_height=px)
    return out

prs = Presentation(); prs.slide_width=SLIDE_W; prs.slide_height=SLIDE_H
blank = prs.slide_layouts[6]

def new_slide(bg=WHITE):
    _new_slide_mark()
    s = prs.slides.add_slide(blank)
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE,0,0,SLIDE_W,SLIDE_H)
    r.fill.solid(); r.fill.fore_color.rgb=bg; r.line.fill.background(); r.shadow.inherit=False
    return s

def _i(v): return Emu(int(round(float(v))))

def rect(slide,x,y,w,h,fill,line=None,rounded=False,line_w=0.75):
    x,y,w,h = _i(x),_i(y),_i(w),_i(h)
    shp = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    s = slide.shapes.add_shape(shp,x,y,w,h)
    if fill is None: s.fill.background()
    else: s.fill.solid(); s.fill.fore_color.rgb=fill
    if line is None: s.line.fill.background()
    else: s.line.color.rgb=line; s.line.width=Pt(line_w)
    s.shadow.inherit=False
    if rounded:
        try: s.adjustments[0]=0.045
        except Exception: pass
    _rec("rect",x,y,w,h)
    return s

def circle(slide,x,y,d,fill,line=None,line_w=0.75):
    x,y,d = _i(x),_i(y),_i(d)
    c = slide.shapes.add_shape(MSO_SHAPE.OVAL,x,y,d,d)
    if fill is None: c.fill.background()
    else: c.fill.solid(); c.fill.fore_color.rgb=fill
    if line is None: c.line.fill.background()
    else: c.line.color.rgb=line; c.line.width=Pt(line_w)
    c.shadow.inherit=False; return c

def hline(slide,x,y,w,color=BORDER,wt=0.75):
    x,y,w=_i(x),_i(y),_i(w)
    ln=slide.shapes.add_connector(1,x,y,x+w,y); ln.line.color.rgb=color; ln.line.width=Pt(wt)
    ln.shadow.inherit=False; return ln

def vline(slide,x,y,h,color=BORDER,wt=0.75):
    x,y,h=_i(x),_i(y),_i(h)
    ln=slide.shapes.add_connector(1,x,y,x,y+h); ln.line.color.rgb=color; ln.line.width=Pt(wt)
    ln.shadow.inherit=False; return ln

def _spc(run,p): run._r.get_or_add_rPr().set('spc',str(int(p*100)))

def text(slide,x,y,w,h,t,*,font=BODY,size=14,bold=False,color=DARK,align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP,ls=1.3,tracking=None,italic=False,space_after=None):
    x,y,w,h=_i(x),_i(y),_i(w),_i(h)
    tb=slide.shapes.add_textbox(x,y,w,h); tf=tb.text_frame
    tf.margin_left=tf.margin_right=0; tf.margin_top=tf.margin_bottom=0
    tf.word_wrap=True; tf.vertical_anchor=anchor
    # record for QA
    if isinstance(t,str):
        _rec("text",x,y,w,h,text=t,font=font,size=size,bold=bold,tracking=(tracking or 0),ls=ls,align=str(align))
    else:
        # flatten paragraphs -> record each paragraph line with its dominant size
        paras = t if (t and isinstance(t[0],list)) else [t]
        for para in paras:
            seg_txt="".join(seg for seg,_ in para)
            mx=max((st.get('size',size) for _,st in para), default=size)
            mfont=para[0][1].get('font',font) if para else font
            _rec("text",x,y,w,h,text=seg_txt,font=mfont,size=mx,bold=bold,tracking=(tracking or 0),ls=ls,align=str(align),mixed=True)
    if isinstance(t,str):
        for i,line in enumerate(t.split('\n')):
            p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
            p.alignment=align; p.line_spacing=ls
            if space_after is not None: p.space_after=Pt(space_after)
            r=p.add_run(); r.text=line
            r.font.name=font; r.font.size=Pt(size); r.font.bold=bold
            r.font.italic=italic; r.font.color.rgb=color
            if tracking is not None: _spc(r,tracking)
    else:
        # list of paragraphs, each paragraph is a list of (seg, style) OR a single (seg, style)
        if t and isinstance(t[0], tuple):
            t = [t]
        for i,para in enumerate(t):
            p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
            p.alignment=align; p.line_spacing=ls
            if space_after is not None: p.space_after=Pt(space_after)
            for seg,st in para:
                r=p.add_run(); r.text=seg
                r.font.name=st.get('font',font); r.font.size=Pt(st.get('size',size))
                r.font.bold=st.get('bold',bold); r.font.italic=st.get('italic',italic)
                r.font.color.rgb=st.get('color',color)
                if 'tracking' in st: _spc(r,st['tracking'])
                elif tracking is not None: _spc(r,tracking)
    return tb

def eyebrow(slide,x,y,t,color=BRAND,w=Inches(12)):
    return text(slide,x,y,w,Inches(0.3),t.upper(),font=HEAD,size=10,bold=True,color=color,tracking=2.4,ls=1.0)

def icon(slide,name,x,y,size,hexcolor,sw=2.0):
    return slide.shapes.add_picture(icon_png(name,hexcolor,sw=sw),_i(x),_i(y),width=_i(size),height=_i(size))

def logo(slide,x,y,width,dark=False):
    return slide.shapes.add_picture("logo_white.png" if dark else "logo_blue.png",_i(x),_i(y),width=_i(width))

def img_fit(slide, path, x, y, w, h):
    """Place an image contained within a box (letterboxed), centered."""
    im = Image.open(path); iw,ih = im.size
    boxr = w/h; imr = iw/ih
    if imr > boxr:
        nw = w; nh = int(w*ih/iw)
    else:
        nh = h; nw = int(h*iw/ih)
    nx = x + (w-nw)//2; ny = y + (h-nh)//2
    return slide.shapes.add_picture(path, int(nx), int(ny), width=int(nw), height=int(nh))

def sparkle(slide,x,y,d,color=BRAND):
    x,y,d=_i(x),_i(y),_i(d)
    try: st=slide.shapes.add_shape(MSO_SHAPE.STAR_4_POINT,x,y,d,d)
    except Exception: st=slide.shapes.add_shape(MSO_SHAPE.STAR_5_POINT,x,y,d,d)
    st.fill.solid(); st.fill.fore_color.rgb=color; st.line.fill.background(); st.shadow.inherit=False; return st

def sparkles_tr(slide,color=BRAND):
    sparkle(slide,Inches(12.42),Inches(0.34),Inches(0.42),color)
    sparkle(slide,Inches(12.15),Inches(0.70),Inches(0.26),color)

def footer(slide,idx,total,label,dark=False):
    c = LAV if dark else MUTED
    text(slide,M_L,Inches(7.12),Inches(9),Inches(0.3),label,font=HEAD,size=8.5,color=c,tracking=1.6,bold=True)
    text(slide,Inches(11.0),Inches(7.12),Inches(1.833),Inches(0.3),f"{idx:02d} / {total:02d}",
         font=HEAD,size=8.5,color=c,tracking=1.6,bold=True,align=PP_ALIGN.RIGHT)

def std_header(slide, eb, title_l1, title_l2=None, lead=None, eb_color=BRAND):
    eyebrow(slide,M_L,Inches(0.52),eb,color=eb_color)
    text(slide,M_L,Inches(0.88),Inches(12),Inches(0.6),title_l1,font=HEAD,size=25,bold=True,color=DARK,ls=1.05)
    ny=Inches(1.40)
    if title_l2:
        text(slide,M_L,Inches(1.36),Inches(12),Inches(0.6),title_l2,font=HEAD,size=25,bold=True,color=BRAND,ls=1.05)
        ny=Inches(1.92)
    if lead:
        text(slide,M_L,ny,Inches(11.9),Inches(0.5),lead,font=BODY,size=12.5,color=MUTED,ls=1.4)
        ny=ny+Inches(0.52)
    return ny

def save(path):
    prs.save(path)
