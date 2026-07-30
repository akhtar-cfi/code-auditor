#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from helpers import *
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

TOTAL = 20

# ---------- local diagram helpers ----------
def chip(s,x,y,w,h,label,fill=BRAND_LITE,tc=BRAND,line=None,size=8.5):
    rect(s,x,y,w,h,fill,line=line,rounded=True)
    text(s,x,y,w,h,label,font=HEAD,size=size,bold=True,color=tc,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE,tracking=0.6,ls=1.0)

def arrow(s,x,y,color=RGBColor(0xC0,0xBD,0xD6),size=0.22):
    icon(s,"chevron-right",x,y,Inches(size),color)

# ============================================================= 1. COVER
def cover():
    s = new_slide(WHITE)
    band_w = Inches(3.6)
    rect(s, SLIDE_W-band_w, 0, band_w, SLIDE_H, BRAND)
    sparkle(s, SLIDE_W-Inches(0.95), Inches(0.55), Inches(0.46), WHITE)
    sparkle(s, SLIDE_W-Inches(1.32), Inches(0.98), Inches(0.26), LAV)
    tags = ["EVIDENCE & INDEX","MODEL FRAMEWORK","FINANCING PATHWAY","POLICY REPRESENTATION","GATED FEASIBILITY"]
    ty = Inches(2.55)
    for t in tags:
        circle(s, SLIDE_W-band_w+Inches(0.5), ty+Inches(0.02), Inches(0.1), LAV)
        text(s, SLIDE_W-band_w+Inches(0.75), ty-Inches(0.06), Inches(2.7), Inches(0.3), t,
             font=HEAD, size=10, bold=True, color=WHITE, tracking=1.3)
        ty += Inches(0.5)
    logo(s, M_L, Inches(0.62), Inches(2.4))
    eyebrow(s, M_L, Inches(2.1), "Discussion draft  ·  prepared for Sarla Aviation")
    text(s, M_L, Inches(2.55), Inches(8.9), Inches(1.4), "Aerial Emergency\nMedical Services in India",
         font=HEAD, size=39, bold=True, color=DARK, ls=1.02)
    text(s, M_L, Inches(4.02), Inches(9.0), Inches(0.5), "A partnership proposal from Crashfree India",
         font=HEAD, size=22, bold=True, color=BRAND, ls=1.02)
    text(s, M_L, Inches(4.85), Inches(8.4), Inches(1.0),
         "How Crashfree India’s evidence and convening work could support a medical-eVTOL agenda — "
         "sequenced behind certification, and governed independently of any commercial interest.",
         font=BODY, size=13, color=MUTED, ls=1.45)
    hline(s, M_L, Inches(6.2), Inches(8.4))
    text(s, M_L, Inches(6.38), Inches(8.4), Inches(0.3),
         "Sarla Aviation   ×   Crashfree India   ·   July 2026",
         font=HEAD, size=11, bold=True, color=DARK, tracking=1.0)
    text(s, M_L, Inches(6.74), Inches(8.4), Inches(0.5),
         "Nothing here is agreed. Slides 16–20 are an evidence appendix; slide 19 lists claims still requiring verification.",
         font=BODY, size=9.5, color=MUTED, italic=True, ls=1.35)

# ============================================================= 2. CONTENTS
def contents():
    s = new_slide(WHITE)
    logo(s, M_L, Inches(0.55), Inches(2.0))
    sparkles_tr(s)
    eyebrow(s, M_L, Inches(1.5), "Contents")
    text(s, M_L, Inches(1.85), Inches(11), Inches(0.6), "What we understand, and what we can add.",
         font=HEAD, size=26, bold=True, color=DARK)
    items = [
        ("01","Understanding & value","Slides 3–4","Sarla’s ask, and where Crashfree India can add evidence and access"),
        ("02","The opportunity","Slides 5–6","India’s post-crash care system, and the three aerial services"),
        ("03","The programme","Slides 7–13","Index, evidence-to-decision, NRSB, regulation, a gated pilot, governance"),
        ("04","Structure & next steps","Slides 14–15","Stakeholders to engage, and immediate actions"),
        ("05","Appendix","Slides 16–20","Sanjeevani, benchmark, claims to verify, and sources"),
    ]
    y = Inches(2.95); colw = Inches(11.93)
    for num,title,rng,desc in items:
        text(s, M_L, y-Inches(0.05), Inches(0.9), Inches(0.6), num, font=HEAD, size=22, bold=True, color=BRAND)
        text(s, M_L+Inches(1.0), y-Inches(0.06), Inches(3.6), Inches(0.4), title, font=HEAD, size=15, bold=True, color=DARK)
        text(s, M_L+Inches(4.7), y-Inches(0.02), Inches(5.5), Inches(0.5), desc, font=BODY, size=11.5, color=MUTED, ls=1.3)
        text(s, M_L+Inches(10.6), y-Inches(0.02), Inches(1.33), Inches(0.4), rng, font=HEAD, size=9.5, bold=True, color=MUTED, tracking=0.8, align=PP_ALIGN.RIGHT)
        y += Inches(0.78)
        if num != "05": hline(s, M_L, y-Inches(0.24), colw)
    footer(s, 2, TOTAL, "CONTENTS")

# ============================================================= 3. WHAT WE HEARD
def understanding():
    s = new_slide(WHITE)
    std_header(s, "01  ·  Understanding & value",
               "What we heard from you.",
               "Our read-back — tell us where it is wrong.",
               "From Sarla’s approach to IRSC and Crashfree India, May–June 2026.")
    sparkles_tr(s)
    rows = [
        ("A recognised use case","Emergency medical transport named as a priority in India’s advanced air mobility policy."),
        ("A route to demonstrate","A defined corridor and pathway to prove a medical eVTOL under proper regulatory cover."),
        ("Policy support","Airspace, sandbox testing and a certification pathway for a medical-transport aircraft."),
        ("A credible, neutral ally","Advocacy carried by an institution with government standing and no commercial stake."),
    ]
    y0 = Inches(2.75); rowh = Inches(0.82)
    for i,(ti,body) in enumerate(rows):
        y = y0 + i*rowh
        text(s, M_L, y, Inches(0.5), Inches(0.4), f"0{i+1}", font=HEAD, size=15, bold=True, color=BRAND)
        text(s, M_L+Inches(0.7), y-Inches(0.02), Inches(4.2), Inches(0.6), ti, font=HEAD, size=13.5, bold=True, color=DARK, anchor=MSO_ANCHOR.MIDDLE, ls=1.1)
        text(s, M_L+Inches(5.1), y, Inches(6.8), Inches(0.7), body, font=BODY, size=11.5, color=MUTED, anchor=MSO_ANCHOR.MIDDLE, ls=1.35)
        if i<3: hline(s, M_L, y+rowh-Inches(0.09), CONTENT_W)
    rect(s, M_L, Inches(6.35), CONTENT_W, Inches(0.5), BRAND_LITE, rounded=True)
    text(s, M_L+Inches(0.3), Inches(6.35), CONTENT_W-Inches(0.6), Inches(0.5),
         [[("We have read your public positioning — the Shunya eVTOL, the free air-ambulance ambition, and the Aster DM, Blue Dot, Aeromed and Urban Air Port partnerships.",{'color':DARK,'size':10.5,'font':BODY})]],
         anchor=MSO_ANCHOR.MIDDLE, ls=1.2)
    footer(s, 3, TOTAL, "01 · UNDERSTANDING & VALUE")

# ============================================================= 4. WHAT CFI ADDS
def value_add():
    s = new_slide(WHITE)
    std_header(s, "01  ·  Understanding & value",
               "What Crashfree India and IRSC bring —",
               "and, honestly, what they cannot.",
               "We are road-safety institutions, not an aviation company — which is where the value lies.")
    lx = M_L; lw = Inches(6.7); y = Inches(2.5)
    rows = [
        ("search","Evidence, not advocacy","An audit-grade base — a post-crash-care index, a costed white paper, corridor analytics — that argues on data."),
        ("landmark","Convening & government access","IRSC’s council and ministry relationships, plus an active engagement pathway into the National Road Safety Board."),
        ("shield-check","Independence","No aircraft to sell. Findings are published whoever they favour — the condition for government to act on them."),
        ("git-merge","Framing","Connecting aerial EMS to measured post-crash-care gaps that health and transport ministries already recognise."),
    ]
    for ic,ti,body in rows:
        circle(s, lx, y, Inches(0.48), BRAND_LITE)
        icon(s, ic, lx+Inches(0.12), y+Inches(0.12), Inches(0.24), BRAND)
        text(s, lx+Inches(0.68), y-Inches(0.04), lw-Inches(0.68), Inches(0.3), ti, font=HEAD, size=13, bold=True, color=DARK)
        text(s, lx+Inches(0.68), y+Inches(0.3), lw-Inches(0.68), Inches(0.6), body, font=BODY, size=10.5, color=MUTED, ls=1.36)
        y += Inches(1.02)
    rx = Inches(7.75); rw = Inches(4.88); ry = Inches(2.5); rh = Inches(4.2)
    rect(s, rx, ry, rw, rh, BRAND, rounded=True)
    text(s, rx+Inches(0.4), ry+Inches(0.42), rw-Inches(0.8), Inches(0.4), "The honest scope", font=HEAD, size=15, bold=True, color=WHITE)
    text(s, rx+Inches(0.4), ry+Inches(1.0), rw-Inches(0.8), Inches(1.5),
         "No single organisation changes India’s emergency-care system on its own. It is large, and responsibility is spread across many agencies and states.",
         font=BODY, size=11.5, color=WHITE, ls=1.45)
    hline(s, rx+Inches(0.4), ry+Inches(2.75), rw-Inches(0.8), color=LAV_DK)
    text(s, rx+Inches(0.4), ry+Inches(2.9), rw-Inches(0.8), Inches(1.1),
         "Crashfree India’s role is narrower and durable: establish the evidence and the policy agenda, "
         "and keep the work independent of any commercial interest.",
         font=BODY, size=11.5, color=LAV, ls=1.42)
    footer(s, 4, TOTAL, "01 · UNDERSTANDING & VALUE")

# ============================================================= 5. WHERE INDIA STANDS
def india_stands():
    s = new_slide(WHITE)
    std_header(s, "02  ·  The opportunity",
               "India’s post-crash care system exists,",
               "but is fragmented and barely linked to aerial EMS.",
               "The gap is standardisation and integration — a road-safety and health-system problem, not aircraft certification.")
    colw = Inches(5.86); gap = Inches(0.2); lx = M_L; rx = M_L+colw+gap; y0 = Inches(2.75)
    text(s, lx, y0, colw, Inches(0.3), "IN PLACE", font=HEAD, size=10, bold=True, color=SUCCESS, tracking=1.6)
    left = [
        ("ERSS-112","The unified national emergency number any dispatch route must use."),
        ("108 / 102 ambulance systems","State-run emergency and referral transport, often via PPP operators."),
        ("Standards & financing","Ambulance code (AIS-125), trauma-care initiatives and cashless-treatment schemes."),
    ]
    yy = y0+Inches(0.42)
    for ti,body in left:
        rect(s, lx, yy, colw, Inches(1.02), INK_CARD, line=BORDER, rounded=True)
        icon(s, "check", lx+Inches(0.25), yy+Inches(0.3), Inches(0.3), SUCCESS)
        text(s, lx+Inches(0.8), yy+Inches(0.14), colw-Inches(1.05), Inches(0.3), ti, font=HEAD, size=12, bold=True, color=DARK)
        text(s, lx+Inches(0.8), yy+Inches(0.48), colw-Inches(1.05), Inches(0.5), body, font=BODY, size=10, color=MUTED, ls=1.3)
        yy += Inches(1.14)
    text(s, rx, y0, colw, Inches(0.3), "NOT YET STANDARDISED OR DOCUMENTED", font=HEAD, size=10, bold=True, color=WARNING, tracking=1.4)
    right = [
        ("No documented national HEMS framework","No publicly documented national HEMS clinical framework identified."),
        ("No 112 / 108 aerial protocol","No national protocol connects the emergency numbers to aerial assets."),
        ("No published outcomes registry","No standardised HEMS mission-and-outcome data identified."),
    ]
    yy = y0+Inches(0.42)
    for ti,body in right:
        rect(s, rx, yy, colw, Inches(1.02), WHITE, line=BORDER, rounded=True)
        icon(s, "minus", rx+Inches(0.25), yy+Inches(0.3), Inches(0.3), WARNING)
        text(s, rx+Inches(0.8), yy+Inches(0.14), colw-Inches(1.05), Inches(0.3), ti, font=HEAD, size=12, bold=True, color=DARK)
        text(s, rx+Inches(0.8), yy+Inches(0.48), colw-Inches(1.05), Inches(0.5), body, font=BODY, size=10, color=MUTED, ls=1.3)
        yy += Inches(1.14)
    footer(s, 5, TOTAL, "02 · THE OPPORTUNITY")

# ============================================================= 6. THREE SERVICES
def services():
    s = new_slide(WHITE)
    std_header(s, "02  ·  The opportunity",
               "Three aerial services are often conflated.",
               "Sanjeevani, the obvious precedent, is a helicopter.",
               "A policy that fits one does not fit the others. We keep the framework platform-neutral.")
    cards = [
        ("plane","Fixed-wing aeromedical","Long-distance inter-facility transfer. Runway-dependent and planned.","Out of scope","Established private market", MUTED),
        ("helicopter","Helicopter EMS (HEMS)","Scene response and urgent transfer. Often weather-constrained; Sanjeevani was scoped for sunrise-to-sunset operations.","The precedent","One govt-supported service", BRAND),
        ("zap","eVTOL-based EMS","No civil-certified eVTOL identified in India (verify with DGCA); payload, range and weather performance unproven for clinical use.","Prospective","Regulatory groundwork only", DARK),
    ]
    cw = Inches(3.83); gap = Inches(0.22); x0 = M_L; y0 = Inches(2.72); ch = Inches(2.5)
    for i,(ic,ti,body,tag,pos,tc) in enumerate(cards):
        x = x0 + i*(cw+gap)
        rect(s, x, y0, cw, ch, INK_CARD, line=BORDER, rounded=True)
        icon(s, ic, x+Inches(0.3), y0+Inches(0.28), Inches(0.38), DARK)
        text(s, x+Inches(0.3), y0+Inches(0.8), cw-Inches(0.6), Inches(0.4), ti, font=HEAD, size=13, bold=True, color=DARK)
        text(s, x+Inches(0.3), y0+Inches(1.24), cw-Inches(0.6), Inches(1.0), body, font=BODY, size=10, color=MUTED, ls=1.35)
        chip(s, x+Inches(0.3), y0+ch-Inches(0.5), Inches(1.5), Inches(0.32), tag.upper(),
             fill=(BRAND_LITE if tc==BRAND else BORDER), tc=(BRAND if tc==BRAND else MUTED))
        text(s, x+Inches(1.95), y0+ch-Inches(0.5), cw-Inches(2.2), Inches(0.32), pos, font=BODY, size=8.3, color=MUTED, anchor=MSO_ANCHOR.MIDDLE, ls=1.1)
    py = Inches(5.55)
    rect(s, M_L, py, CONTENT_W, Inches(1.15), BRAND, rounded=True)
    text(s, M_L+Inches(0.4), py+Inches(0.22), Inches(3.3), Inches(0.75),
         "Read Sanjeevani\nas a precedent", font=HEAD, size=13, bold=True, color=WHITE, ls=1.12, anchor=MSO_ANCHOR.MIDDLE)
    vline(s, M_L+Inches(4.0), py+Inches(0.24), Inches(0.66), color=LAV_DK)
    text(s, M_L+Inches(4.35), py+Inches(0.2), CONTENT_W-Inches(4.7), Inches(0.78),
         [[("Sanjeevani shows a government-supported HEMS service can be launched — a ",{'color':WHITE,'size':11,'font':BODY}),
           ("policy and operating precedent.",{'color':LAV,'size':11,'bold':True,'font':HEAD}),
           (" It is a helicopter service, and no published clinical, safety, outcome or cost evaluation has been identified. It is not yet a clinical template.",{'color':WHITE,'size':11,'font':BODY})]],
         ls=1.38, anchor=MSO_ANCHOR.MIDDLE)
    footer(s, 6, TOTAL, "02 · THE OPPORTUNITY")

# ============================================================= 7. THE INDEX (data method)
def index_slide():
    s = new_slide(WHITE)
    std_header(s, "03  ·  The programme",
               "The Index can identify where aerial",
               "response merits testing.",
               "Post-crash care is WHO’s fifth pillar of road safety; the state-level assessment method is Crashfree India’s own.")
    # left: what it assesses (method dimensions)
    lx = M_L; lw = Inches(6.1); y0 = Inches(2.72)
    text(s, lx, y0, lw, Inches(0.3), "A STATE MATURITY ASSESSMENT — NOT A LEAGUE TABLE", font=HEAD, size=9.5, bold=True, color=BRAND, tracking=1.0)
    dims = [
        ("timer","Emergency response time","Time from incident to first medical contact."),
        ("ambulance","Ambulance coverage & equipping","Reach and readiness of 108 / 102 fleets by district."),
        ("hospital","Trauma-care access","Time to a hospital able to treat the injury."),
        ("layers","High-fatality, high-transfer-delay clusters","Where fatalities and slow transfer coincide."),
    ]
    yy = y0+Inches(0.45)
    for ic,ti,body in dims:
        circle(s, lx, yy, Inches(0.46), BRAND_LITE)
        icon(s, ic, lx+Inches(0.11), yy+Inches(0.11), Inches(0.24), BRAND)
        text(s, lx+Inches(0.66), yy-Inches(0.02), lw-Inches(0.66), Inches(0.3), ti, font=HEAD, size=12, bold=True, color=DARK, ls=1.05)
        text(s, lx+Inches(0.66), yy+Inches(0.28), lw-Inches(0.66), Inches(0.4), body, font=BODY, size=9.7, color=MUTED, ls=1.28)
        yy += Inches(0.86)
    # right: from cluster to a candidate corridor (selection filter) — a funnel of criteria
    rx = Inches(7.15); rw = Inches(5.48); ry = Inches(2.72); rh = Inches(3.5)
    rect(s, rx, ry, rw, rh, BRAND, rounded=True)
    text(s, rx+Inches(0.4), ry+Inches(0.34), rw-Inches(0.8), Inches(0.3), "A CLUSTER IS NOT AUTOMATICALLY A CORRIDOR", font=HEAD, size=9.5, bold=True, color=LAV, tracking=0.8)
    text(s, rx+Inches(0.4), ry+Inches(0.72), rw-Inches(0.8), Inches(0.5),
         "Corridor selection must also weigh:", font=BODY, size=11, color=WHITE, ls=1.3)
    crit = ["Trauma burden & ambulance response","Receiving-hospital capability","Airspace, landing sites & weather","Payload, range & sustainable funding"]
    yy = ry+Inches(1.25)
    for c in crit:
        circle(s, rx+Inches(0.42), yy+Inches(0.05), Inches(0.12), LAV)
        text(s, rx+Inches(0.72), yy-Inches(0.04), rw-Inches(1.1), Inches(0.3), c, font=BODY, size=11, color=WHITE, ls=1.2)
        yy += Inches(0.46)
    text(s, M_L, Inches(6.5), CONTENT_W, Inches(0.4),
         [[("The analysis identifies locations where aerial response warrants feasibility assessment. ",{'color':DARK,'size':10.5,'font':BODY}),
           ("It must be able to conclude that aerial EMS — or any specific platform — is not viable in a given setting.",{'color':MUTED,'size':10.5,'italic':True,'font':BODY})]], ls=1.25)
    footer(s, 7, TOTAL, "03 · THE PROGRAMME")

# ============================================================= 8. EVIDENCE TO DECISION (flow)
def evidence_flow():
    s = new_slide(WHITE)
    std_header(s, "03  ·  The programme",
               "From evidence to decision.",
               None,
               "The programme runs as a sequence, not a set of parallel promises. Every stage can stop the next.")
    stages = [
        ("database","Evidence","Post-crash-care Index · Sanjeevani study · independent eVTOL feasibility"),
        ("file-text","Synthesis","Model HEMS clinical framework · costed financing & legal pathway"),
        ("landmark","Representation","MoRTH · MoCA / DGCA · NRSB working groups"),
        ("git-branch","Gated decision","Proceed, adapt, or stop — on the evidence, not the timeline"),
    ]
    n=len(stages); cw=Inches(2.75); gap=Inches(0.32); x0=M_L; y0=Inches(2.85); ch=Inches(2.05)
    for i,(ic,ti,body) in enumerate(stages):
        x=x0+i*(cw+gap)
        rect(s,x,y0,cw,ch,INK_CARD,line=BORDER,rounded=True)
        circle(s,x+Inches(0.28),y0+Inches(0.26),Inches(0.56),BRAND_LITE)
        icon(s,ic,x+Inches(0.43),y0+Inches(0.41),Inches(0.26),BRAND)
        text(s,x+Inches(0.28),y0+Inches(0.98),cw-Inches(0.56),Inches(0.35),ti,font=HEAD,size=13,bold=True,color=DARK)
        text(s,x+Inches(0.28),y0+Inches(1.36),cw-Inches(0.56),Inches(0.6),body,font=BODY,size=9.5,color=MUTED,ls=1.3)
        if i<n-1: arrow(s,x+cw+Inches(0.04),y0+ch/2-Inches(0.13))
    # workstream owners strip (aligned with existing programme)
    ws = [("Post-Crash Care Index","CFI-led"),("Sanjeevani evidence study","CFI · AIIMS Rishikesh"),
          ("Model clinical framework","Joint · clinical panel"),("Financing & legal pathway","CFI · legal counsel"),
          ("eVTOL feasibility","Independent · commissioned"),("Standing stakeholder forum","IRSC-led")]
    y=Inches(5.35); text(s,M_L,y,CONTENT_W,Inches(0.3),"SIX WORKSTREAMS",font=HEAD,size=9.5,bold=True,color=BRAND,tracking=1.2)
    y=Inches(5.73); cw2=(CONTENT_W-2*Inches(0.2))/3
    for i,(name,owner) in enumerate(ws):
        col=i%3; row=i//3
        x=M_L+col*(cw2+Inches(0.2)); yy=y+row*Inches(0.62)
        circle(s,x+Inches(0.06),yy+Inches(0.08),Inches(0.1),BRAND)
        text(s,x+Inches(0.3),yy-Inches(0.03),cw2-Inches(0.3),Inches(0.3),name,font=HEAD,size=10.5,bold=True,color=DARK)
        text(s,x+Inches(0.3),yy+Inches(0.24),cw2-Inches(0.3),Inches(0.3),owner,font=BODY,size=9,color=MUTED)
    footer(s, 8, TOTAL, "03 · THE PROGRAMME")

# ============================================================= 9. NRSB
def nrsb():
    s = new_slide(WHITE)
    std_header(s, "03  ·  The programme",
               "NRSB provides a near-term policy channel.",
               None,
               "The National Road Safety Board (MV Act, s.215B) is empowered to constitute technical working groups of independent experts.")
    lx = M_L; lw = Inches(6.2); y0 = Inches(2.55)
    text(s, lx, y0, lw, Inches(0.3), "WHERE AERIAL EMS FITS", font=HEAD, size=9.5, bold=True, color=BRAND, tracking=1.2)
    wgs = [
        ("WG-5","Post-crash care, policy standards & state implementation — the natural home."),
        ("WG-3","Safe vehicles & future mobility — where a medical eVTOL is a vehicle question."),
        ("WG-4","Data, crash investigation & research — the performance index."),
    ]
    yy = y0+Inches(0.42)
    for code,body in wgs:
        rect(s, lx, yy, lw, Inches(0.72), BRAND_LITE, line=BRAND, rounded=True, line_w=1.0)
        text(s, lx+Inches(0.2), yy, Inches(0.85), Inches(0.72), code, font=HEAD, size=12, bold=True, color=BRAND, anchor=MSO_ANCHOR.MIDDLE)
        text(s, lx+Inches(1.05), yy, lw-Inches(1.3), Inches(0.72), body, font=BODY, size=10, color=DARK, anchor=MSO_ANCHOR.MIDDLE, ls=1.22)
        yy += Inches(0.84)
    rx = Inches(7.25); rw = Inches(5.38); ry = Inches(2.55); rh = Inches(3.15)
    rect(s, rx, ry, rw, rh, BRAND, rounded=True)
    text(s, rx+Inches(0.4), ry+Inches(0.34), rw-Inches(0.8), Inches(0.3), "HOW WE ENGAGE", font=HEAD, size=9.5, bold=True, color=LAV, tracking=1.2)
    pts = [
        ("Crashfree India applies independently","CFI’s NRSB engagement (WG-2 and WG-5) is already planned and proceeds on its own account."),
        ("Sarla contributes disclosed technical inputs","On aircraft capability — not a route for a partner to join the Board."),
        ("The partnership does not create the channel","It is a pre-existing road-safety mechanism CFI already works through."),
    ]
    yy = ry+Inches(0.72)
    for ti,body in pts:
        circle(s, rx+Inches(0.4), yy+Inches(0.05), Inches(0.12), LAV)
        text(s, rx+Inches(0.68), yy-Inches(0.05), rw-Inches(1.05), Inches(0.3), ti, font=HEAD, size=11.5, bold=True, color=WHITE, ls=1.1)
        text(s, rx+Inches(0.68), yy+Inches(0.25), rw-Inches(1.05), Inches(0.5), body, font=BODY, size=10, color=LAV, ls=1.3)
        yy += Inches(0.8)
    text(s, M_L, Inches(6.7), CONTENT_W, Inches(0.3),
         [[("Working-group names, the expert-nomination process and any deadline are taken from the NRSB invitation, not a public notice — confirm against the invitation before acting.",{'color':MUTED,'size':9,'italic':True,'font':BODY})]])
    footer(s, 9, TOTAL, "03 · THE PROGRAMME")

# ============================================================= 10. SPF
def spf():
    s = new_slide(WHITE)
    std_header(s, "03  ·  The programme",
               "The Startup Policy Forum is a possible",
               "industry channel — to explore, not to rely on.",
               "An option for raising emergency medical transport as an ecosystem-level use case.")
    lx = M_L; lw = Inches(6.3); y0 = Inches(2.55)
    text(s, lx, y0, lw, Inches(0.3), "WHAT IT IS (VERIFIED)", font=HEAD, size=9.5, bold=True, color=BRAND, tracking=1.2)
    facts = [
        ("A startup policy alliance","Launched December 2024, led by Shweta Rajpal Kohli; signed an MoU with DPIIT / Startup India."),
        ("A deep-tech & drone track","Its #100DesiDeepTechs cohort spans Drones & Unmanned Aerial Systems, EVs and robotics."),
    ]
    yy = y0+Inches(0.42)
    for ti,body in facts:
        rect(s, lx, yy, lw, Inches(1.0), INK_CARD, line=BORDER, rounded=True)
        text(s, lx+Inches(0.25), yy+Inches(0.14), lw-Inches(0.45), Inches(0.3), ti, font=HEAD, size=12.5, bold=True, color=DARK)
        text(s, lx+Inches(0.25), yy+Inches(0.46), lw-Inches(0.45), Inches(0.5), body, font=BODY, size=10, color=MUTED, ls=1.3)
        yy += Inches(1.14)
    rx = Inches(7.35); rw = Inches(5.28); ry = Inches(2.55); rh = Inches(2.35)
    rect(s, rx, ry, rw, rh, BRAND, rounded=True)
    text(s, rx+Inches(0.4), ry+Inches(0.32), rw-Inches(0.8), Inches(0.3), "HOW IT COULD HELP", font=HEAD, size=9.5, bold=True, color=LAV, tracking=1.2)
    text(s, rx+Inches(0.4), ry+Inches(0.7), rw-Inches(0.8), Inches(1.5),
         "An industry-side channel to raise emergency medical transport as a shared use case, keeping the "
         "ask at ecosystem level rather than one company’s. A coalition reads better to regulators than a single voice.",
         font=BODY, size=11, color=WHITE, ls=1.42)
    text(s, M_L, Inches(6.35), CONTENT_W, Inches(0.5),
         [[("Not documented: ",{'color':WARNING,'size':9.5,'bold':True,'font':HEAD}),
           ("Sarla’s membership and any SPF air-mobility or EMS workstream. Any SPF engagement is exploratory, and Crashfree India’s evidence work does not depend on it.",{'color':MUTED,'size':9.5,'italic':True,'font':BODY})]], ls=1.25)
    footer(s, 10, TOTAL, "03 · THE PROGRAMME")

# ============================================================= 11. REGULATORY TIMELINE
def reg_timeline():
    s = new_slide(WHITE)
    std_header(s, "03  ·  The programme",
               "The aviation framework is advancing;",
               "the clinical layer has no equivalent record.",
               "Aviation milestones are documented in India’s own ICAO submission. The clinical layer is not.")
    # timeline axis
    ax_y = Inches(3.75); x_start = Inches(1.55); x_end = Inches(11.8)
    hline(s, x_start, ax_y, x_end-x_start, color=RGBColor(0xCF,0xCB,0xE8), wt=2.0)
    nodes = [
        ("Sep 2024","Vertiport circular","ADAC 01/2024"),
        ("Sep 2024","VTOL type-cert circular","AEAC 01/2024"),
        ("Apr 2025","VCA crew rating","FCL 01/2025"),
        ("Jul 2025","ICAO AAM paper","6 working groups; sandbox testing discussed"),
        ("Jul 2026","First PinS approach","Helicopters — one procedure"),
    ]
    n=len(nodes); span=(x_end-x_start)
    for i,(date,ti,sub) in enumerate(nodes):
        cx = x_start + int(span*i/(n-1))
        circle(s, cx-Inches(0.09), ax_y-Inches(0.09), Inches(0.18), BRAND)
        # alternate above/below
        if i%2==0:
            text(s, cx-Inches(0.9), ax_y-Inches(1.15), Inches(1.8), Inches(0.3), date, font=HEAD, size=10, bold=True, color=BRAND, align=PP_ALIGN.CENTER)
            text(s, cx-Inches(0.9), ax_y-Inches(0.85), Inches(1.8), Inches(0.3), ti, font=HEAD, size=10.5, bold=True, color=DARK, align=PP_ALIGN.CENTER, ls=1.05)
            text(s, cx-Inches(0.9), ax_y-Inches(0.5), Inches(1.8), Inches(0.35), sub, font=BODY, size=8.5, color=MUTED, align=PP_ALIGN.CENTER, ls=1.1)
        else:
            text(s, cx-Inches(0.9), ax_y+Inches(0.2), Inches(1.8), Inches(0.3), date, font=HEAD, size=10, bold=True, color=BRAND, align=PP_ALIGN.CENTER)
            text(s, cx-Inches(0.9), ax_y+Inches(0.5), Inches(1.8), Inches(0.3), ti, font=HEAD, size=10.5, bold=True, color=DARK, align=PP_ALIGN.CENTER, ls=1.05)
            text(s, cx-Inches(0.9), ax_y+Inches(0.85), Inches(1.8), Inches(0.35), sub, font=BODY, size=8.5, color=MUTED, align=PP_ALIGN.CENTER, ls=1.1)
    # clinical no-record strip
    py=Inches(5.55)
    rect(s, M_L, py, CONTENT_W, Inches(1.15), INK_CARD, line=BORDER, rounded=True)
    icon(s, "file-x", M_L+Inches(0.35), py+Inches(0.36), Inches(0.42), WARNING)
    text(s, M_L+Inches(1.05), py+Inches(0.2), Inches(3.2), Inches(0.75), "No equivalent\nclinical record", font=HEAD, size=12.5, bold=True, color=DARK, ls=1.12, anchor=MSO_ANCHOR.MIDDLE)
    vline(s, M_L+Inches(4.4), py+Inches(0.24), Inches(0.66), color=BORDER)
    text(s, M_L+Inches(4.75), py+Inches(0.2), CONTENT_W-Inches(5.1), Inches(0.78),
         "No publicly documented national HEMS clinical framework, no national 112 / 108 aerial-dispatch "
         "protocol, and no standardised outcomes registry has been identified. The programme’s work sits here.",
         font=BODY, size=10.5, color=MUTED, ls=1.4, anchor=MSO_ANCHOR.MIDDLE)
    footer(s, 11, TOTAL, "03 · THE PROGRAMME")

# ============================================================= 12. GATED PILOT PATHWAY
def pilot():
    s = new_slide(WHITE)
    std_header(s, "03  ·  The programme",
               "The pilot must follow certification —",
               "not precede it.",
               "A sandbox permits testing; it does not waive type certification, operating approval, clinical governance or liability. No patient flies before those are in place.")
    stages = [
        ("1","clipboard-list","Desktop feasibility","Payload, range, weather, airspace and landing-site analysis; corridor shortlist from the Index."),
        ("2","monitor","Simulated missions","Dispatch modelling; time saved vs ground transfer; reliability under real conditions."),
        ("3","plane","Non-patient flight trials","Aircraft trials with no patients, under existing rules and sandbox testing provisions."),
        ("4","heart-pulse","Governed demonstration","Real dispatches only after certification, operating approval and clinical governance."),
    ]
    n=len(stages); cw=Inches(2.72); gap=Inches(0.13); x0=M_L; y0=Inches(3.1); ch=Inches(2.35)
    gate_after=2  # gate between stage 3 (index2) and 4
    for i,(num,ic,ti,body) in enumerate(stages):
        x=x0+i*(cw+gap)
        is_last=(i==n-1)
        rect(s,x,y0,cw,ch,(BRAND_LITE if is_last else INK_CARD),line=(BRAND if is_last else BORDER),rounded=True,line_w=(1.0 if is_last else 0.75))
        text(s,x+Inches(0.24),y0+Inches(0.2),Inches(0.6),Inches(0.4),num,font=HEAD,size=17,bold=True,color=BRAND)
        icon(s,ic,x+cw-Inches(0.64),y0+Inches(0.24),Inches(0.32),BRAND)
        text(s,x+Inches(0.24),y0+Inches(0.85),cw-Inches(0.48),Inches(0.55),ti,font=HEAD,size=12,bold=True,color=DARK,ls=1.1)
        text(s,x+Inches(0.24),y0+Inches(1.4),cw-Inches(0.48),Inches(0.9),body,font=BODY,size=9.3,color=MUTED,ls=1.32)
    # certification gate marker between stage 3 and 4
    gx = x0+3*(cw+gap)-Inches(0.075)
    vline(s, gx, y0-Inches(0.35), ch+Inches(0.7), color=DANGER, wt=1.6)
    rect(s, gx-Inches(1.0), y0-Inches(0.62), Inches(2.0), Inches(0.32), RGBColor(0xFD,0xE9,0xEA), rounded=True)
    text(s, gx-Inches(1.0), y0-Inches(0.62), Inches(2.0), Inches(0.32), "CERTIFICATION GATE", font=HEAD, size=8.5, bold=True, color=DANGER, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, tracking=0.6)
    # what a pilot can / cannot show
    py=Inches(6.02)
    text(s, M_L, py, Inches(12.0), Inches(0.3),
         [[("A corridor pilot can measure: ",{'color':SUCCESS,'size':10,'bold':True,'font':HEAD}),
           ("dispatch feasibility, time saved, reliability, cost, safety and mission suitability.",{'color':MUTED,'size':10,'font':BODY})]], ls=1.2)
    text(s, M_L, py+Inches(0.38), Inches(12.0), Inches(0.3),
         [[("It cannot show that aerial EMS ‘saves lives’: ",{'color':DANGER,'size':10,'bold':True,'font':HEAD}),
           ("clinical-outcome evidence needs a much larger, stronger study design than one corridor can provide.",{'color':MUTED,'size':10,'font':BODY})]], ls=1.2)
    footer(s, 12, TOTAL, "03 · THE PROGRAMME")

# ============================================================= 13. GOVERNANCE
def governance():
    s = new_slide(WHITE)
    std_header(s, "03  ·  The programme",
               "Independent governance is essential",
               "when an OEM funds the work.",
               None)
    # governance diagram (left)
    lx=M_L; y0=Inches(2.5)
    def gbox(x,y,w,h,title,sub,fill,tc,bd=None):
        rect(s,x,y,w,h,fill,line=bd,rounded=True)
        text(s,x+Inches(0.18),y+Inches(0.12),w-Inches(0.36),Inches(0.3),title,font=HEAD,size=11.5,bold=True,color=tc)
        text(s,x+Inches(0.18),y+Inches(0.42),w-Inches(0.36),Inches(0.5),sub,font=BODY,size=8.8,color=(LAV if fill==BRAND else MUTED),ls=1.2)
    bw=Inches(2.9); bh=Inches(0.92)
    gbox(lx,y0,bw,bh,"Sarla Aviation","Funder + disclosed technical inputs",INK_CARD,DARK,bd=BORDER)
    # firewall
    fy=y0+Inches(1.15)
    rect(s,lx,fy,bw,Inches(0.5),RGBColor(0xFD,0xE9,0xEA),rounded=True)
    icon(s,"shield",lx+Inches(0.2),fy+Inches(0.11),Inches(0.28),DANGER)
    text(s,lx+Inches(0.6),fy,bw-Inches(0.7),Inches(0.5),"Procurement firewall",font=HEAD,size=10.5,bold=True,color=DANGER,anchor=MSO_ANCHOR.MIDDLE)
    gbox(lx,fy+Inches(0.72),bw,bh,"Crashfree India","Implements the evidence work",BRAND,WHITE)
    gbox(lx,fy+Inches(0.72)+Inches(1.15),bw,bh,"Independent chair / IRSC","Convenes; signs off; right to publish",INK_CARD,DARK,bd=BORDER)
    # connectors
    for cy in (y0+bh, fy+Inches(0.5), fy+Inches(0.72)+bh, fy+Inches(0.72)+Inches(1.15)-Inches(0.0)):
        pass
    vline(s,lx+bw/2,y0+bh,Inches(0.23),color=RGBColor(0xC0,0xBD,0xD6),wt=1.4)
    vline(s,lx+bw/2,fy+Inches(0.5),Inches(0.22),color=RGBColor(0xC0,0xBD,0xD6),wt=1.4)
    vline(s,lx+bw/2,fy+Inches(0.72)+bh,Inches(0.23),color=RGBColor(0xC0,0xBD,0xD6),wt=1.4)
    # right: 8 safeguards
    rx=Inches(6.4); rw=Inches(6.23); ry=Inches(2.5)
    text(s,rx,ry,rw,Inches(0.3),"EIGHT CONTROLS, WRITTEN INTO THE MoU",font=HEAD,size=9.5,bold=True,color=BRAND,tracking=1.0)
    safeguards=[
        ("Independent chair","not appointed by any funder"),
        ("Public disclosure","of all funding and partner interests"),
        ("No privileged access","no partner sees drafts early"),
        ("Procurement firewall","recusal from tenders; no OEM-specific specs"),
        ("Published entry criteria","funding buys no technical rights"),
        ("Independent peer review","before publication"),
        ("No partner branding","on any regulatory submission"),
        ("Right to publish","negative findings, whoever they favour"),
    ]
    cw2=(rw-Inches(0.2))/2; yy0=ry+Inches(0.42)
    for i,(ti,body) in enumerate(safeguards):
        col=i%2; row=i//2
        x=rx+col*(cw2+Inches(0.2)); y=yy0+row*Inches(0.98)
        rect(s,x,y,cw2,Inches(0.86),INK_CARD,line=BORDER,rounded=True)
        text(s,x+Inches(0.18),y+Inches(0.12),cw2-Inches(0.34),Inches(0.3),f"{i+1}  {ti}",font=HEAD,size=10.5,bold=True,color=DARK)
        text(s,x+Inches(0.18),y+Inches(0.42),cw2-Inches(0.34),Inches(0.4),body,font=BODY,size=9,color=MUTED,ls=1.2)
    footer(s, 13, TOTAL, "03 · THE PROGRAMME")

# ============================================================= 14. STAKEHOLDERS
def stakeholders():
    s = new_slide(WHITE)
    std_header(s, "04  ·  Structure & next steps",
               "The stakeholders to engage.",
               None,
               "Institutional roles are drawn from published mandates; confirm each affiliation before any approach.")
    groups = [
        ("AVIATION","plane", [("MoCA","AAM policy"),("DGCA","Certification & rules"),("AAI / ATM","Airspace & approaches")]),
        ("HEALTH SYSTEM","heart-pulse", [("MoHFW / NHM","State EMS & standards"),("NHA","Entitlement routes"),("AIIMS Rishikesh","HEMS experience")]),
        ("ROAD SAFETY","triangle-alert", [("MoRTH","Black-spot & golden-hour"),("NRSB","Working groups"),("NHAI","Corridors & helipads"),("SaveLIFE","Post-crash evidence")]),
        ("INDUSTRY","users", [("Startup Policy Forum","Ecosystem channel"),("FICCI · CII","Industry forums"),("Sarla Aviation","Founding partner"),("IRDAI / insurers","Permit precondition")]),
    ]
    x0=M_L; y0=Inches(2.6); gap=Inches(0.16); cw=(CONTENT_W-3*gap)/4
    for gi,(gname,gicon,rows) in enumerate(groups):
        x=x0+gi*(cw+gap)
        circle(s,x,y0,Inches(0.4),BRAND_LITE); icon(s,gicon,x+Inches(0.1),y0+Inches(0.1),Inches(0.2),BRAND)
        text(s,x+Inches(0.52),y0+Inches(0.02),cw-Inches(0.52),Inches(0.3),gname,font=HEAD,size=10,bold=True,color=BRAND,tracking=0.6,anchor=MSO_ANCHOR.MIDDLE)
        yy=y0+Inches(0.56); chip_h=Inches(0.74)
        for label,desc in rows:
            rect(s,x,yy,cw,chip_h,INK_CARD,line=BORDER,rounded=True)
            text(s,x+Inches(0.2),yy+Inches(0.12),cw-Inches(0.36),Inches(0.3),label,font=HEAD,size=11,bold=True,color=DARK)
            text(s,x+Inches(0.2),yy+Inches(0.42),cw-Inches(0.36),Inches(0.28),desc,font=BODY,size=8.6,color=MUTED,ls=1.12)
            yy+=chip_h+Inches(0.12)
    footer(s, 14, TOTAL, "04 · STRUCTURE & NEXT STEPS")

# ============================================================= 15. NEXT ACTIONS
def next_actions():
    s = new_slide(WHITE)
    std_header(s, "04  ·  Structure & next steps",
               "Three immediate actions.",
               None,
               "Small commitments — none of them asks anyone to sign up to the whole programme.")
    cards = [
        ("01","Working session","Align the structure. Receive Sarla’s objectives, free-service economics and proposed disclosed technical inputs in writing.","calendar-clock"),
        ("02","Confirm the facts that gate sequencing","The NRSB invitation terms, and whether a MoCA UAM consultation is actually open (with the notice and closing date).","search-check"),
        ("03","Light MoU, then council","A tripartite MoU carrying the eight governance controls, then a joint presentation to the IRSC council.","file-signature"),
    ]
    cw=Inches(3.83); gap=Inches(0.22); x0=M_L; y0=Inches(2.75); ch=Inches(3.05)
    for i,(num,ti,body,ic) in enumerate(cards):
        x=x0+i*(cw+gap)
        rect(s,x,y0,cw,ch,INK_CARD,line=BORDER,rounded=True)
        rect(s,x,y0,Inches(1.0),Inches(0.6),BRAND,rounded=True)
        text(s,x,y0,Inches(1.0),Inches(0.6),num,font=HEAD,size=17,bold=True,color=WHITE,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
        icon(s,ic,x+cw-Inches(0.68),y0+Inches(0.16),Inches(0.32),BRAND)
        text(s,x+Inches(0.28),y0+Inches(0.92),cw-Inches(0.56),Inches(0.7),ti,font=HEAD,size=13.5,bold=True,color=DARK,ls=1.1)
        text(s,x+Inches(0.28),y0+Inches(1.62),cw-Inches(0.56),Inches(1.3),body,font=BODY,size=10.5,color=MUTED,ls=1.4)
    text(s, M_L, Inches(6.35), CONTENT_W, Inches(0.4),
         [[("The aim is modest and durable: establish the evidence and the agenda, and keep the work independent.",{'color':MUTED,'size':11,'italic':True,'font':BODY})]])
    footer(s, 15, TOTAL, "04 · STRUCTURE & NEXT STEPS")

# ============================================================= 16. APPENDIX DIVIDER
def appendix_divider():
    s = new_slide(BRAND)
    logo(s, M_L, Inches(0.6), Inches(2.2), dark=True)
    text(s, Inches(8.7), Inches(0.3), Inches(4.4), Inches(4.4), "04", font=HEAD, size=190, bold=True, color=LAV_DK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    eyebrow(s, M_L, Inches(3.0), "Appendix", color=LAV)
    text(s, M_L, Inches(3.4), Inches(8), Inches(1.8), "Evidence and\nsources", font=HEAD, size=50, bold=True, color=WHITE, ls=1.02)
    text(s, M_L, Inches(5.5), Inches(7.5), Inches(0.8),
         "What is established, what is reported but unverified, and where each claim comes from.",
         font=BODY, size=13, color=LAV, italic=True, ls=1.4)
    text(s, M_L, Inches(6.7), Inches(12), Inches(0.3),
         "Slide 17  Project Sanjeevani    ·    Slide 18  International benchmark    ·    Slide 19  Claims to verify    ·    Slide 20  Sources",
         font=HEAD, size=9.5, bold=True, color=LAV, tracking=0.6)
    text(s, Inches(11.0), Inches(7.12), Inches(1.833), Inches(0.3), f"16 / {TOTAL}", font=HEAD, size=8.5, color=LAV, tracking=1.6, bold=True, align=PP_ALIGN.RIGHT)

# ============================================================= 17. SANJEEVANI DETAIL
def sanjeevani_detail():
    s = new_slide(WHITE)
    std_header(s, "04  ·  Appendix",
               "Project Sanjeevani — a precedent,",
               "not yet a clinical template.",
               "A joint initiative of MoCA, MoHFW and the Government of Uttarakhand, based at AIIMS Rishikesh. A helicopter HEMS service.")
    lx=M_L; rx=Inches(6.85); colw=Inches(5.75); y0=Inches(2.72)
    text(s, lx, y0, colw, Inches(0.3), "ESTABLISHED FROM OFFICIAL SOURCES", font=HEAD, size=10, bold=True, color=SUCCESS, tracking=1.2)
    text(s, rx, y0, colw, Inches(0.3), "REPORTED — DO NOT QUOTE EXTERNALLY", font=HEAD, size=10, bold=True, color=WARNING, tracking=1.2)
    est=[("Launched October 2024","Inaugurated at AIIMS Rishikesh, 29 Oct 2024."),
         ("A joint initiative","MoCA, MoHFW and Uttarakhand. Funding split not established."),
         ("Scoped as a pilot","MoCA’s EOI sought one helicopter for a limited period."),
         ("Free at point of use","Reported as free to the patient.")]
    rep=[("Mission & hours figures","60+ patients, 74+ flight hours appear in mid-2025 communications; not traced to a primary dataset."),
         ("Coverage claims","150 km radius, all 13 districts, 24-hour alerting — reported, not confirmed."),
         ("Operational status","Present aircraft availability and any interruption unconfirmed."),
         ("Effectiveness","No published clinical, safety, outcome or cost evaluation identified.")]
    for col_x,data,col in [(lx,est,SUCCESS),(rx,rep,WARNING)]:
        yy=y0+Inches(0.42)
        for ti,body in data:
            rect(s,col_x,yy,colw,Inches(0.84),INK_CARD,line=BORDER,rounded=True)
            circle(s,col_x+Inches(0.22),yy+Inches(0.34),Inches(0.15),col)
            text(s,col_x+Inches(0.54),yy+Inches(0.11),colw-Inches(0.74),Inches(0.3),ti,font=HEAD,size=11,bold=True,color=DARK)
            text(s,col_x+Inches(0.54),yy+Inches(0.4),colw-Inches(0.74),Inches(0.4),body,font=BODY,size=9.2,color=MUTED,ls=1.24)
            yy+=Inches(0.94)
    text(s, M_L, Inches(6.5), CONTENT_W, Inches(0.4),
         [[("Defensible statement:  ",{'color':BRAND,'size':10.5,'bold':True,'font':HEAD}),
           ("Sanjeevani shows a government-supported HEMS operation can be launched in India. Whether it saves lives, and at what cost, remains to be evaluated.",{'color':MUTED,'size':10.5,'italic':True,'font':BODY})]], ls=1.25)
    footer(s, 17, TOTAL, "04 · APPENDIX")

# ============================================================= 18. BENCHMARK
def benchmark(FLAGS):
    s = new_slide(WHITE)
    std_header(s, "04  ·  Appendix",
               "Four comparator systems,",
               "four different designs.",
               "India is shown for comparison, not as a fifth mature system. System design only — not like-for-like volumes.")
    countries=[("de","Germany","Non-profit operators under state tenders","Statutory health insurance","State control centres"),
               ("no","Norway","Ministry of Health via regional enterprises","State-funded","Regional EMCCs"),
               ("gb","United Kingdom","21 charities; NHS clinical governance","Charitable donation","NHS ambulance trusts"),
               ("us","United States","Private, hospital & community operators","Mixed insurance & self-pay","State & county EMS"),
               ("in","India","Non-scheduled operators; one HEMS service","No standard purchasing route","No verified national protocol")]
    x0=M_L; y0=Inches(2.75); labelw=Inches(2.7); coln=5; cw=(CONTENT_W-labelw)/coln
    hy=y0
    for i,(code,name,owner,fund,disp) in enumerate(countries):
        cx=x0+labelw+i*cw; fp=FLAGS.get(code)
        if fp and os.path.exists(fp):
            img_fit(s,fp,cx+Inches(0.05),hy,Inches(0.4),Inches(0.3))
            text(s,cx+Inches(0.52),hy-Inches(0.02),cw-Inches(0.5),Inches(0.34),name,font=HEAD,size=9.5,bold=True,color=(BRAND if code=="in" else DARK),anchor=MSO_ANCHOR.MIDDLE)
        else:
            text(s,cx,hy,cw,Inches(0.34),name,font=HEAD,size=9.5,bold=True,color=(BRAND if code=="in" else DARK))
    hline(s,x0,hy+Inches(0.44),CONTENT_W,color=BORDER)
    rowlabels=["Institutional owner","Funding model","Dispatch"]
    data_rows=[[c[2] for c in countries],[c[3] for c in countries],[c[4] for c in countries]]
    ry=hy+Inches(0.6)
    for r,(rlabel,vals) in enumerate(zip(rowlabels,data_rows)):
        text(s,x0,ry+Inches(0.05),labelw-Inches(0.2),Inches(0.6),rlabel,font=HEAD,size=10.5,bold=True,color=DARK)
        for i,v in enumerate(vals):
            cx=x0+labelw+i*cw
            text(s,cx,ry,cw-Inches(0.15),Inches(1.0),v,font=BODY,size=8.7,color=(BRAND if i==4 else MUTED),ls=1.22)
        ry+=Inches(1.05)
        if r<2: hline(s,x0,ry-Inches(0.16),CONTENT_W,color=BORDER)
    text(s, M_L, Inches(6.72), CONTENT_W, Inches(0.4),
         [[("Fleet and mission-volume figures are omitted: national counts use incompatible definitions, years and counting bases.",{'color':MUTED,'size':9,'italic':True,'font':BODY})]])
    footer(s, 18, TOTAL, "04 · APPENDIX")

# ============================================================= 19. CLAIMS TO VERIFY
def claims():
    s = new_slide(WHITE)
    std_header(s, "04  ·  Appendix",
               "Claims still requiring verification.",
               None,
               "Listed so the argument’s load-bearing points are visible. Re-confirm each before external circulation.")
    items=[
        ("NRSB working groups","Six-group names, the expert-nomination process and any deadline.","Confirm against the NRSB invitation."),
        ("Certified eVTOL in India","‘No civil-certified eVTOL’ is a current-status claim.","Verify against the DGCA register."),
        ("MoCA UAM consultation","Whether a consultation window is currently open.","Obtain the exact notice and closing date."),
        ("Airspace expansion for medical transport","No official source located for this specific claim.","Removed pending a government communication."),
        ("Sanjeevani figures & status","Missions, hours, radius, coverage and current status.","Written confirmation from AIIMS Rishikesh & MoCA."),
        ("SPF membership & workstream","Sarla’s membership and any SPF air-mobility/EMS work.","Confirm directly with SPF."),
    ]
    y0=Inches(2.55); colw=Inches(5.86); gap=Inches(0.2)
    for i,(claim,status,how) in enumerate(items):
        col=i%2; row=i//2
        x=M_L+col*(colw+gap); y=y0+row*Inches(1.35)
        rect(s,x,y,colw,Inches(1.2),INK_CARD,line=BORDER,rounded=True)
        text(s,x+Inches(0.22),y+Inches(0.14),colw-Inches(0.44),Inches(0.3),claim,font=HEAD,size=11.5,bold=True,color=DARK)
        text(s,x+Inches(0.22),y+Inches(0.44),colw-Inches(0.44),Inches(0.35),status,font=BODY,size=9.3,color=MUTED,ls=1.22)
        text(s,x+Inches(0.22),y+Inches(0.82),colw-Inches(0.44),Inches(0.3),
             [[("→  ",{'color':BRAND,'size':9.3,'bold':True,'font':HEAD}),(how,{'color':BRAND,'size':9.3,'bold':True,'font':HEAD})]],ls=1.15)
    footer(s, 19, TOTAL, "04 · APPENDIX")

# ============================================================= 20. SOURCES
def sources():
    s = new_slide(WHITE)
    std_header(s, "04  ·  Appendix",
               "Sources",
               None,
               "Numbered references used throughout. Retrieve each before external circulation.")
    refs=[
        ("[1]","DGCA ADAC 01 of 2024 — Vertiports. 5 Sep 2024."),
        ("[2]","DGCA AEAC 01 of 2024 — VTOL type certification. 11 Sep 2024."),
        ("[3]","DGCA FCL 01 of 2025 — VCA crew rating. 30 Apr 2025."),
        ("[4]","ICAO A42-WP/166 — ‘Advanced Air Mobility in India’, presented by India, 29 Jul 2025 (sandbox testing; working groups). icao.int"),
        ("[5]","DGCA CAR Section 8, Series S, Part VII — Aeromedical transportation."),
        ("[6]","MoCA — EOI, HEMS at AIIMS Rishikesh; Sanjeevani releases (Uttarakhand, 3 Dec 2025; PIB, 29 Oct 2024)."),
        ("[7]","MoCA — first Point-in-Space approach for helicopters, 1 Jul 2026."),
        ("[8]","Cochrane Review CD009228 — HEMS for adults with major trauma (2015). cochrane.org"),
        ("[9]","PIB / MoRTH — National Road Safety Board powers, PRID 1845883; NRSB Rules 2025."),
        ("[10]","National Road Safety Board — working-group invitation (source for WG names, process, deadline)."),
        ("[11]","Startup Policy Forum — public materials on launch, DPIIT MoU and #100DesiDeepTechs, 2024–26."),
        ("[12]","International comparators — Air Ambulances UK (2026); FAA HAA data (2025); Norwegian & German HEMS structures."),
        ("[13]","Sarla Aviation — public reporting (Shunya; air-ambulance partnerships) and correspondence, May–June 2026."),
    ]
    x0=M_L; y0=Inches(2.35); colw=Inches(5.9)
    half=7
    for i,(num,body) in enumerate(refs):
        col=0 if i<half else 1; row=i if i<half else i-half
        x=x0+col*(colw+Inches(0.2)); y=y0+row*Inches(0.66)
        text(s,x,y,Inches(0.5),Inches(0.3),num,font=HEAD,size=9.5,bold=True,color=BRAND)
        text(s,x+Inches(0.5),y,colw-Inches(0.5),Inches(0.6),body,font=BODY,size=9.2,color=MUTED,ls=1.26)
    footer(s, 20, TOTAL, "04 · APPENDIX")

FLAGS = {"de":"flags/de.png","no":"flags/no.png","gb":"flags/gb.png","us":"flags/us.png","in":"flags/in.png"}

def build():
    cover(); contents(); understanding(); value_add(); india_stands(); services()
    index_slide(); evidence_flow(); nrsb(); spf(); reg_timeline(); pilot(); governance()
    stakeholders(); next_actions(); appendix_divider(); sanjeevani_detail()
    benchmark(FLAGS); claims(); sources()
    save("CFI_AerialEMS_Sarla_v8.pptx")
    print("saved CFI_AerialEMS_Sarla_v8.pptx")

if __name__ == "__main__":
    build()
