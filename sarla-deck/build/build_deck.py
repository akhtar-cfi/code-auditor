#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from helpers import *
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

TOTAL = 19  # updated if slide count changes

# ============================================================= 1. COVER
def cover():
    s = new_slide(WHITE)
    # right brand band
    band_w = Inches(3.7)
    rect(s, SLIDE_W-band_w, 0, band_w, SLIDE_H, BRAND)
    # sparkles on band
    sparkle(s, SLIDE_W-Inches(0.95), Inches(0.55), Inches(0.5), WHITE)
    sparkle(s, SLIDE_W-Inches(1.35), Inches(1.0), Inches(0.3), LAV)
    # tags list on band
    tags = ["EVIDENCE INDEX","CONVENING","WHITE PAPER","GOVT REPRESENTATION","UAM SUBMISSION","DEMONSTRATION PILOT"]
    ty = Inches(2.35)
    for t in tags:
        circle(s, SLIDE_W-band_w+Inches(0.55), ty+Inches(0.02), Inches(0.11), LAV)
        text(s, SLIDE_W-band_w+Inches(0.82), ty-Inches(0.06), Inches(2.7), Inches(0.3), t,
             font=HEAD, size=10.5, bold=True, color=WHITE, tracking=1.4)
        ty += Inches(0.52)
    # logo
    logo(s, M_L, Inches(0.62), Inches(2.5))
    # eyebrow
    eyebrow(s, M_L, Inches(2.05), "A partnership proposal  ·  prepared for Sarla Aviation")
    # title
    text(s, M_L, Inches(2.5), Inches(8.9), Inches(1.5), "Aerial Emergency\nMedical Services in India",
         font=HEAD, size=40, bold=True, color=DARK, ls=1.02)
    text(s, M_L, Inches(4.02), Inches(11.0), Inches(0.7), "What Crashfree India can build with you",
         font=HEAD, size=30, bold=True, color=BRAND, ls=1.02)
    # lead
    text(s, M_L, Inches(4.95), Inches(8.2), Inches(0.9),
         "A neutral, evidence-led programme that turns your medical-eVTOL vision into a fundable, "
         "government-facing national agenda — starting with the one thing that decides whether a "
         "casualty survives: post-crash care.",
         font=BODY, size=13, color=MUTED, ls=1.45)
    hline(s, M_L, Inches(6.25), Inches(8.2))
    text(s, M_L, Inches(6.42), Inches(8.2), Inches(0.3),
         "Crashfree India   ·   for Sarla Aviation   ·   July 2026",
         font=HEAD, size=11, bold=True, color=DARK, tracking=1.0)
    text(s, M_L, Inches(6.78), Inches(8.2), Inches(0.5),
         "A discussion draft. Nothing here is agreed. Slides 15–19 are an evidence appendix; "
         "the final slide lists claims still requiring verification and sources.",
         font=BODY, size=9.5, color=MUTED, italic=True, ls=1.35)

# ============================================================= 2. CONTENTS
def contents():
    s = new_slide(WHITE)
    logo(s, M_L, Inches(0.55), Inches(2.1))
    sparkles_tr(s)
    eyebrow(s, M_L, Inches(1.5), "Contents")
    text(s, M_L, Inches(1.85), Inches(11), Inches(0.7), "What we understand, and what we can add.",
         font=HEAD, size=27, bold=True, color=DARK)
    text(s, M_L, Inches(2.5), Inches(11), Inches(0.4),
         "A short proposal, then the evidence behind it.", font=BODY, size=13, color=MUTED)
    items = [
        ("01","Understanding & value","Slides 3–4","What we heard from you, and what Crashfree India brings to it"),
        ("02","The opportunity","Slides 5–6","Where India stands, and why post-crash care is the opening"),
        ("03","What we would build","Slides 7–11","The Post-Crash Care Index, workstreams, NRSB, SPF and a pilot"),
        ("04","Structure & next steps","Slides 12–14","Roles, stakeholders to engage, and immediate actions"),
        ("05","Appendix","Slides 15–19","Sanjeevani, regulation, benchmark, verification and sources"),
    ]
    y = Inches(3.35)
    colw = Inches(11.93)
    for num,title,rng,desc in items:
        text(s, M_L, y-Inches(0.05), Inches(0.9), Inches(0.6), num, font=HEAD, size=22, bold=True, color=BRAND)
        text(s, M_L+Inches(1.0), y-Inches(0.06), Inches(3.4), Inches(0.4), title, font=HEAD, size=15, bold=True, color=DARK)
        text(s, M_L+Inches(4.5), y-Inches(0.02), Inches(5.7), Inches(0.5), desc, font=BODY, size=11.5, color=MUTED, ls=1.3)
        text(s, M_L+Inches(10.6), y-Inches(0.02), Inches(1.33), Inches(0.4), rng, font=HEAD, size=9.5, bold=True, color=MUTED, tracking=0.8, align=PP_ALIGN.RIGHT)
        y += Inches(0.62)
        if num != "05": hline(s, M_L, y-Inches(0.16), colw)
    footer(s, 2, TOTAL, "CONTENTS")

# ============================================================= 3. WHAT WE HEARD
def understanding():
    s = new_slide(WHITE)
    std_header(s, "01  ·  Understanding & value",
               "Here is what we heard from you —",
               "tell us where we have it wrong.",
               "From Sarla Aviation’s approach to IRSC and Crashfree India, May–June 2026. This slide is our read-back, not our position.")
    sparkles_tr(s)
    cards = [
        ("target","A recognised use case","Medical / emergency transport should be a named priority in India’s advanced air mobility policy — not an afterthought behind cargo and passenger UAM."),
        ("route","A corridor to prove it","A defined demonstration corridor — ideally an accident-prone highway stretch — where a medical eVTOL can fly real missions under regulatory cover."),
        ("landmark","Policy tailwinds","Airspace access, sandbox provisions and a certification pathway that let a medical-transport aircraft operate before the full framework matures."),
        ("handshake","A credible, neutral ally","Joint advocacy carried by an institution with government standing and no commercial stake — so the case reads as public interest, not a sales pitch."),
    ]
    cw = Inches(2.83); gap = Inches(0.22); x0 = M_L; y0 = Inches(2.75); ch = Inches(3.55)
    for i,(ic,ti,body) in enumerate(cards):
        x = x0 + i*(cw+gap)
        rect(s, x, y0, cw, ch, INK_CARD, line=BORDER, rounded=True)
        circle(s, x+Inches(0.28), y0+Inches(0.3), Inches(0.62), BRAND_LITE)
        icon(s, ic, x+Inches(0.45), y0+Inches(0.47), Inches(0.28), BRAND)
        text(s, x+Inches(0.28), y0+Inches(1.12), cw-Inches(0.56), Inches(0.6), ti, font=HEAD, size=13.5, bold=True, color=DARK, ls=1.1)
        text(s, x+Inches(0.28), y0+Inches(1.72), cw-Inches(0.56), Inches(1.7), body, font=BODY, size=10.5, color=MUTED, ls=1.4)
    # closing strip — cite their real public positioning to show we've done the homework
    rect(s, M_L, Inches(6.36), CONTENT_W, Inches(0.56), BRAND_LITE, rounded=True)
    text(s, M_L+Inches(0.3), Inches(6.44), CONTENT_W-Inches(0.6), Inches(0.4),
         [[("We’ve read your public positioning — ",{'color':DARK,'size':10.5,'font':BODY}),
           ("Shunya",{'color':BRAND,'size':10.5,'bold':True,'font':HEAD}),
           (", the free-of-cost air-ambulance ambition, and the Aster DM, Blue Dot, Aeromed and Urban Air Port partnerships. ",{'color':DARK,'size':10.5,'font':BODY}),
           ("This proposal builds on that, not around it.",{'color':BRAND,'size':10.5,'bold':True,'font':HEAD})]],
         anchor=MSO_ANCHOR.MIDDLE, ls=1.25)
    footer(s, 3, TOTAL, "01 · UNDERSTANDING & VALUE")

# ============================================================= 4. WHAT CFI BRINGS
def value_add():
    s = new_slide(WHITE)
    std_header(s, "01  ·  Understanding & value",
               "What Crashfree India brings —",
               "and, honestly, what it cannot.",
               "We are a road-safety institution, not an aviation company. That is precisely the value: we can carry your case where an OEM cannot.")
    # left: what we bring (4 rows)
    lx = M_L; lw = Inches(6.7); y = Inches(2.7)
    rows = [
        ("search","Evidence, not advocacy","An audit-grade research base — the Post-Crash Care Index, a costed white paper, corridor analytics — that makes the case on data."),
        ("landmark","Government standing","Existing relationships across MoRTH, road-safety institutions and the states, and a seat at the table through the National Road Safety Board."),
        ("shield-check","Neutrality that travels","No aircraft to sell. Findings are published whoever they favour — which is what lets government act on them."),
        ("git-merge","Translation","We turn ‘a new aircraft’ into ‘fewer people dying in the golden hour’ — the framing that moves health and transport ministries."),
    ]
    for ic,ti,body in rows:
        circle(s, lx, y, Inches(0.5), BRAND_LITE)
        icon(s, ic, lx+Inches(0.13), y+Inches(0.13), Inches(0.24), BRAND)
        text(s, lx+Inches(0.72), y-Inches(0.04), lw-Inches(0.72), Inches(0.3), ti, font=HEAD, size=13, bold=True, color=DARK)
        text(s, lx+Inches(0.72), y+Inches(0.3), lw-Inches(0.72), Inches(0.6), body, font=BODY, size=10.5, color=MUTED, ls=1.38)
        y += Inches(1.02)
    # right: honesty panel (brand block)
    rx = Inches(7.75); rw = Inches(4.88); ry = Inches(2.7); rh = Inches(4.05)
    rect(s, rx, ry, rw, rh, BRAND, rounded=True)
    icon(s, "sprout", rx+Inches(0.4), ry+Inches(0.4), Inches(0.5), WHITE)
    text(s, rx+Inches(0.4), ry+Inches(1.1), rw-Inches(0.8), Inches(0.4), "The honest scope", font=HEAD, size=15, bold=True, color=WHITE)
    text(s, rx+Inches(0.4), ry+Inches(1.6), rw-Inches(0.8), Inches(1.4),
         "No single organisation — not Crashfree India, not IRSC, not Sarla — changes India’s "
         "emergency-care ecosystem on its own. The system is too large and too fragmented.",
         font=BODY, size=11.5, color=WHITE, ls=1.45)
    hline(s, rx+Inches(0.4), ry+Inches(3.05), rw-Inches(0.8), color=LAV_DK)
    text(s, rx+Inches(0.4), ry+Inches(3.2), rw-Inches(0.8), Inches(0.8),
         [[("What we can do is sow the seeds — put aerial post-crash care on the national agenda and make Sarla the reference case others follow.",{'color':LAV,'size':11.5,'italic':True,'font':BODY})]],
         ls=1.4)
    footer(s, 4, TOTAL, "01 · UNDERSTANDING & VALUE")

# ============================================================= 5. WHERE INDIA STANDS
def india_stands():
    s = new_slide(WHITE)
    std_header(s, "02  ·  The opportunity",
               "India’s aviation stack is moving.",
               "Its post-crash care stack barely exists.",
               "The gap that decides survival is not aircraft certification. It is clinical and emergency-care integration — our terrain, not the OEMs’.")
    sparkles_tr(s)
    # two columns: established (light) vs missing
    colw = Inches(5.86); gap = Inches(0.2)
    lx = M_L; rx = M_L+colw+gap; y0 = Inches(2.72)
    # left header
    text(s, lx, y0, colw, Inches(0.3), "MOVING — AND DOCUMENTED", font=HEAD, size=10, bold=True, color=SUCCESS, tracking=1.6)
    left = [
        ("badge-check","Three DGCA circulars","Vertiports, VCA type-certification and crew rating, 2024–25."),
        ("git-branch","Six AAM working groups","Certification, operating rules, UTM, MRO — all aviation-technical."),
        ("radio","Priority for declared MEDEVAC","Urgent medical evacuation is exempt from flow management."),
    ]
    yy = y0+Inches(0.42)
    for ic,ti,body in left:
        rect(s, lx, yy, colw, Inches(1.06), INK_CARD, line=BORDER, rounded=True)
        circle(s, lx+Inches(0.25), yy+Inches(0.27), Inches(0.5), BRAND_LITE)
        icon(s, ic, lx+Inches(0.38), yy+Inches(0.4), Inches(0.24), BRAND)
        text(s, lx+Inches(0.95), yy+Inches(0.16), colw-Inches(1.2), Inches(0.3), ti, font=HEAD, size=12, bold=True, color=DARK)
        text(s, lx+Inches(0.95), yy+Inches(0.5), colw-Inches(1.2), Inches(0.5), body, font=BODY, size=10, color=MUTED, ls=1.3)
        yy += Inches(1.18)
    # right header
    text(s, rx, y0, colw, Inches(0.3), "MISSING — WHERE WE COME IN", font=HEAD, size=10, bold=True, color=DANGER, tracking=1.6)
    right = [
        ("clipboard-x","No national clinical framework","No dispatch, crew or equipment standard a state could adopt."),
        ("unplug","No 112 / 108 aerial integration","No national protocol connects emergency numbers to aerial assets."),
        ("database","No published outcomes registry","No standardised data on whether missions actually save lives."),
    ]
    yy = y0+Inches(0.42)
    for ic,ti,body in right:
        rect(s, rx, yy, colw, Inches(1.06), WHITE, line=BORDER, rounded=True)
        circle(s, rx+Inches(0.25), yy+Inches(0.27), Inches(0.5), RGBColor(0xFD,0xE9,0xEA))
        icon(s, ic, rx+Inches(0.38), yy+Inches(0.4), Inches(0.24), DANGER)
        text(s, rx+Inches(0.95), yy+Inches(0.16), colw-Inches(1.2), Inches(0.3), ti, font=HEAD, size=12, bold=True, color=DARK)
        text(s, rx+Inches(0.95), yy+Inches(0.5), colw-Inches(1.2), Inches(0.5), body, font=BODY, size=10, color=MUTED, ls=1.3)
        yy += Inches(1.18)
    text(s, M_L, Inches(6.62), CONTENT_W, Inches(0.4),
         [[("The missing column is a health-system and road-safety problem. That is exactly where Crashfree India adds value the aviation framework does not.",{'color':MUTED,'size':11,'italic':True,'font':BODY})]])
    footer(s, 5, TOTAL, "02 · THE OPPORTUNITY")

# ============================================================= 6. THREE SERVICES + SANJEEVANI NUANCE
def services():
    s = new_slide(WHITE)
    std_header(s, "02  ·  The opportunity",
               "Three services get conflated — and Sanjeevani,",
               "the obvious precedent, is a helicopter, not an eVTOL.",
               "A policy that fits one does not fit the others. We keep the framework platform-neutral, and we are precise about what Sanjeevani does and does not prove for you.")
    cards = [
        ("plane","Fixed-wing aeromedical","Long-distance inter-facility transfer. Runway-dependent, planned not dispatched.","Out of scope","Established private market", MUTED),
        ("helicopter","Helicopter EMS (HEMS)","Scene response and urgent transfer, landing near the incident. Weather- and daylight-constrained.","The precedent","One govt-supported service", BRAND),
        ("zap","eVTOL-based EMS","Prospective. No certified aircraft in India; payload, range and weather performance unproven for clinical use.","Sarla’s frontier","Regulatory groundwork only", DARK),
    ]
    cw = Inches(3.83); gap = Inches(0.22); x0 = M_L; y0 = Inches(2.75); ch = Inches(2.55)
    for i,(ic,ti,body,tag,pos,tc) in enumerate(cards):
        x = x0 + i*(cw+gap)
        rect(s, x, y0, cw, ch, INK_CARD, line=BORDER, rounded=True)
        icon(s, ic, x+Inches(0.3), y0+Inches(0.28), Inches(0.4), DARK)
        text(s, x+Inches(0.3), y0+Inches(0.82), cw-Inches(0.6), Inches(0.4), ti, font=HEAD, size=13.5, bold=True, color=DARK)
        text(s, x+Inches(0.3), y0+Inches(1.28), cw-Inches(0.6), Inches(1.0), body, font=BODY, size=10, color=MUTED, ls=1.35)
        # tag chip
        rect(s, x+Inches(0.3), y0+ch-Inches(0.52), Inches(1.55), Inches(0.32), (BRAND_LITE if tc==BRAND else BORDER), rounded=True)
        text(s, x+Inches(0.3), y0+ch-Inches(0.5), Inches(1.55), Inches(0.28), tag.upper(), font=HEAD, size=8.5, bold=True, color=(BRAND if tc==BRAND else MUTED), align=PP_ALIGN.CENTER, tracking=0.8, anchor=MSO_ANCHOR.MIDDLE)
        text(s, x+Inches(1.95), y0+ch-Inches(0.5), cw-Inches(2.2), Inches(0.28), pos, font=BODY, size=8.5, color=MUTED, anchor=MSO_ANCHOR.MIDDLE, ls=1.1)
    # sanjeevani honest panel
    py = Inches(5.62)
    rect(s, M_L, py, CONTENT_W, Inches(1.12), BRAND, rounded=True)
    icon(s, "triangle-alert", M_L+Inches(0.35), py+Inches(0.32), Inches(0.42), WHITE)
    text(s, M_L+Inches(1.05), py+Inches(0.18), Inches(3.4), Inches(0.8),
         "Read Sanjeevani\ncorrectly", font=HEAD, size=13, bold=True, color=WHITE, ls=1.1, anchor=MSO_ANCHOR.MIDDLE)
    vline(s, M_L+Inches(4.55), py+Inches(0.24), Inches(0.64), color=LAV_DK)
    text(s, M_L+Inches(4.85), py+Inches(0.2), CONTENT_W-Inches(5.2), Inches(0.78),
         [[("Project Sanjeevani (AIIMS Rishikesh) is a ",{'color':WHITE,'size':11,'font':BODY}),
           ("helicopter",{'color':LAV,'size':11,'bold':True,'font':HEAD}),
           (" HEMS service. It proves a government-supported HEMS operation can be stood up — a policy precedent and a clinical template. Its ",{'color':WHITE,'size':11,'font':BODY}),
           ("aircraft economics do not map to an eVTOL.",{'color':LAV,'size':11,'bold':True,'font':HEAD}),
           (" Sarla’s platform still needs its own feasibility and demonstration.",{'color':WHITE,'size':11,'font':BODY})]],
         ls=1.4, anchor=MSO_ANCHOR.MIDDLE)
    footer(s, 6, TOTAL, "02 · THE OPPORTUNITY")

# ============================================================= 7. POST-CRASH CARE INDEX
def index_slide():
    s = new_slide(WHITE)
    std_header(s, "03  ·  What we would build",
               "The India Post-Crash Care Index —",
               "the artefact that gives this programme its own gravity.",
               "Crashfree India’s audit method applied to WHO Pillar 5, state by state. A recurring public index, independent of any aircraft timeline.")
    # left: what it measures
    lx = M_L; lw = Inches(6.5); y0 = Inches(2.72)
    text(s, lx, y0, lw, Inches(0.3), "WHAT IT SCORES, STATE BY STATE", font=HEAD, size=10, bold=True, color=BRAND, tracking=1.6)
    measures = [
        ("timer","Emergency response time","How long from crash to first medical contact — the golden-hour test."),
        ("ambulance","Ambulance status & coverage","Availability, equipping and reach of 108 / EMS fleets across districts."),
        ("hospital","Trauma-care access","Distance and time to a hospital that can actually treat the injury."),
        ("skull","Preventable-fatality black-spots","Where people die because care does not arrive — not because roads are worst."),
    ]
    yy = y0+Inches(0.45)
    for ic,ti,body in measures:
        circle(s, lx, yy, Inches(0.5), BRAND_LITE)
        icon(s, ic, lx+Inches(0.13), yy+Inches(0.13), Inches(0.24), BRAND)
        text(s, lx+Inches(0.72), yy-Inches(0.03), lw-Inches(0.72), Inches(0.3), ti, font=HEAD, size=12.5, bold=True, color=DARK)
        text(s, lx+Inches(0.72), yy+Inches(0.3), lw-Inches(0.72), Inches(0.5), body, font=BODY, size=10, color=MUTED, ls=1.32)
        yy += Inches(0.92)
    # right: why it matters for Sarla (brand panel)
    rx = Inches(7.55); rw = Inches(5.08); ry = Inches(2.72); rh = Inches(3.95)
    rect(s, rx, ry, rw, rh, BRAND, rounded=True)
    text(s, rx+Inches(0.4), ry+Inches(0.38), rw-Inches(0.8), Inches(0.3), "WHY IT MATTERS FOR YOU", font=HEAD, size=10, bold=True, color=LAV, tracking=1.6)
    pts = [
        ("A public index nobody can dismiss","It stands on its own — published, cited, recurring — whether or not any aircraft flies this year."),
        ("It finds your corridor","The black-spots it surfaces are exactly where aerial EMS saves the most lives — the evidence base for pilot-site selection."),
        ("It reframes the aircraft","Sarla stops being ‘an eVTOL’ and becomes ‘the answer to a measured, ranked national gap.’"),
    ]
    yy = ry+Inches(0.85)
    for ti,body in pts:
        circle(s, rx+Inches(0.4), yy+Inches(0.05), Inches(0.13), LAV)
        text(s, rx+Inches(0.72), yy-Inches(0.06), rw-Inches(1.1), Inches(0.3), ti, font=HEAD, size=12, bold=True, color=WHITE, ls=1.1)
        text(s, rx+Inches(0.72), yy+Inches(0.28), rw-Inches(1.1), Inches(0.6), body, font=BODY, size=10.5, color=LAV, ls=1.38)
        yy += Inches(1.02)
    footer(s, 7, TOTAL, "03 · WHAT WE WOULD BUILD")

# ============================================================= 8. WORKSTREAMS
def workstreams():
    s = new_slide(WHITE)
    std_header(s, "03  ·  What we would build",
               "Five workstreams Crashfree India can lead —",
               "each a public artefact, not a promise.",
               "The same shape you have seen from us before: build the evidence, convene the room, and take it to government.")
    items = [
        ("bar-chart-3","India Post-Crash Care Index","The audit method applied to WHO Pillar 5 — a recurring public index that ranks states and finds the black-spots."),
        ("users-round","Convening","A national roundtable — MoRTH, MoCA/DGCA, MoHFW/NHA, host state, AIIMS, industry — with quarterly consultations and one public panel."),
        ("file-text","White paper","Evidence review, full regulatory-stack verification, costed financing options, and 3–5 candidate corridors from black-spot data."),
        ("landmark","Representation to government","A formal memorandum to MoRTH and, in parallel, to MoCA/DGCA who hold every aviation lever — with NRSB as a further channel."),
        ("send","UAM consultation submission","A joint submission arguing emergency medical services as a recognised priority use case, with sandbox and corridor provisions."),
    ]
    # 5 cards: top row 3, bottom row 2 (offset) -> use single row of 5 tall-ish? do 3+2
    cw = Inches(3.83); gap = Inches(0.22); ch = Inches(1.72)
    positions = [(0,0),(1,0),(2,0),(0.5,1),(1.5,1)]
    x0 = M_L; y0 = Inches(2.78)
    for (col,row),(ic,ti,body) in zip(positions, items):
        x = x0 + col*(cw+gap); y = y0 + row*(ch+Inches(0.2))
        rect(s, x, y, cw, ch, INK_CARD, line=BORDER, rounded=True)
        circle(s, x+Inches(0.28), y+Inches(0.28), Inches(0.56), BRAND_LITE)
        icon(s, ic, x+Inches(0.43), y+Inches(0.43), Inches(0.26), BRAND)
        text(s, x+Inches(1.02), y+Inches(0.26), cw-Inches(1.25), Inches(0.6), ti, font=HEAD, size=12, bold=True, color=DARK, ls=1.08)
        text(s, x+Inches(0.28), y+Inches(0.92), cw-Inches(0.56), Inches(0.72), body, font=BODY, size=9.7, color=MUTED, ls=1.32)
    footer(s, 8, TOTAL, "03 · WHAT WE WOULD BUILD")

# ============================================================= 9. NRSB (from screenshots, verified content)
def nrsb():
    s = new_slide(WHITE)
    std_header(s, "03  ·  What we would build",
               "The National Road Safety Board is the door —",
               "and it is open right now.",
               "NRSB is operationalising six multidisciplinary Working Groups as its technical backbone, and is inviting outside experts to join. That is a concrete, time-bound way in.")
    # left: the six WGs mini-list
    lx = M_L; lw = Inches(6.35); y0 = Inches(2.72)
    text(s, lx, y0, lw, Inches(0.3), "SIX WORKING GROUPS", font=HEAD, size=10, bold=True, color=BRAND, tracking=1.6)
    wgs = [
        ("WG-1","Safe road users, licensing & enforcement", False),
        ("WG-2","Safe roads, speeds & vulnerable road users", False),
        ("WG-3","Safe vehicles, commercial transport & future mobility", True),
        ("WG-4","Data, crash investigation, research & innovation", True),
        ("WG-5","Post-crash care, policy standards & state implementation", True),
        ("WG-6","Awareness and public outreach", False),
    ]
    yy = y0+Inches(0.42)
    for code,name,hot in wgs:
        fill = BRAND_LITE if hot else WHITE
        rect(s, lx, yy, lw, Inches(0.54), fill, line=(BRAND if hot else BORDER), rounded=True, line_w=(1.0 if hot else 0.75))
        text(s, lx+Inches(0.2), yy, Inches(0.85), Inches(0.54), code, font=HEAD, size=11, bold=True, color=(BRAND if hot else MUTED), anchor=MSO_ANCHOR.MIDDLE)
        text(s, lx+Inches(1.05), yy, lw-Inches(1.55), Inches(0.54), name, font=BODY, size=10, color=DARK, anchor=MSO_ANCHOR.MIDDLE, ls=1.12)
        if hot:
            icon(s, "target", lx+lw-Inches(0.42), yy+Inches(0.16), Inches(0.22), BRAND)
        yy += Inches(0.615)
    # right: our proposal (brand panel)
    rx = Inches(7.4); rw = Inches(5.23); ry = Inches(2.72); rh = Inches(3.95)
    rect(s, rx, ry, rw, rh, BRAND, rounded=True)
    text(s, rx+Inches(0.4), ry+Inches(0.36), rw-Inches(0.8), Inches(0.3), "OUR PROPOSAL TO YOU", font=HEAD, size=10, bold=True, color=LAV, tracking=1.6)
    text(s, rx+Inches(0.4), ry+Inches(0.72), rw-Inches(0.8), Inches(0.8),
         "Apply jointly — Crashfree India and Sarla — into the Working Groups where aerial EMS belongs.",
         font=HEAD, size=13.5, bold=True, color=WHITE, ls=1.18)
    rows = [
        ("WG-5","Post-crash care & state implementation — EMS, trauma care, standards catalogue, district toolkit. The natural home for the Index."),
        ("WG-3","Future mobility — where a medical eVTOL is a vehicle-standards and new-mobility question."),
        ("WG-4","Data & research — crash learning, the Observatory and the Performance Index."),
    ]
    yy = ry+Inches(1.7)
    for code,body in rows:
        text(s, rx+Inches(0.4), yy, Inches(0.9), Inches(0.3), code, font=HEAD, size=10.5, bold=True, color=LAV)
        text(s, rx+Inches(1.2), yy-Inches(0.02), rw-Inches(1.6), Inches(0.6), body, font=BODY, size=10, color=WHITE, ls=1.32)
        yy += Inches(0.72)
    # deadline strip
    text(s, M_L, Inches(6.82), CONTENT_W, Inches(0.3),
         [[("Time-bound: ",{'color':DANGER,'size':10.5,'bold':True,'font':HEAD}),
           ("NRSB invited expert participation with applications to the Working-Group chairs by 3 August 2026. This window sets the pace for everything else.",{'color':MUTED,'size':10.5,'font':BODY,'italic':True})]])
    footer(s, 9, TOTAL, "03 · WHAT WE WOULD BUILD")

# ============================================================= 10. SPF (filled after research)
def spf(FACTS):
    s = new_slide(WHITE)
    std_header(s, "03  ·  What we would build",
               "The Startup Policy Forum gives the agenda",
               "an industry voice — alongside your own.",
               "A coalition reads better than a single company. SPF carries the startup-ecosystem case into policy; we carry the evidence; you carry the aircraft.")
    # left: what SPF is
    lx = M_L; lw = Inches(6.4); y0 = Inches(2.72)
    text(s, lx, y0, lw, Inches(0.3), "WHAT IT IS", font=HEAD, size=10, bold=True, color=BRAND, tracking=1.6)
    yy = y0+Inches(0.42)
    for ic,ti,body in FACTS["about"]:
        circle(s, lx, yy, Inches(0.5), BRAND_LITE)
        icon(s, ic, lx+Inches(0.13), yy+Inches(0.13), Inches(0.24), BRAND)
        text(s, lx+Inches(0.72), yy-Inches(0.03), lw-Inches(0.72), Inches(0.3), ti, font=HEAD, size=12.5, bold=True, color=DARK)
        text(s, lx+Inches(0.72), yy+Inches(0.3), lw-Inches(0.72), Inches(0.6), body, font=BODY, size=10, color=MUTED, ls=1.32)
        yy += Inches(1.0)
    # right: the play (brand panel)
    rx = Inches(7.45); rw = Inches(5.18); ry = Inches(2.72); rh = Inches(3.6)
    rect(s, rx, ry, rw, rh, BRAND, rounded=True)
    text(s, rx+Inches(0.4), ry+Inches(0.36), rw-Inches(0.8), Inches(0.3), "THE PLAY", font=HEAD, size=10, bold=True, color=LAV, tracking=1.6)
    yy = ry+Inches(0.78)
    for ti,body in FACTS["play"]:
        circle(s, rx+Inches(0.4), yy+Inches(0.05), Inches(0.13), LAV)
        text(s, rx+Inches(0.72), yy-Inches(0.06), rw-Inches(1.1), Inches(0.3), ti, font=HEAD, size=12, bold=True, color=WHITE, ls=1.1)
        text(s, rx+Inches(0.72), yy+Inches(0.28), rw-Inches(1.1), Inches(0.6), body, font=BODY, size=10.5, color=LAV, ls=1.36)
        yy += Inches(0.98)
    if FACTS.get("note"):
        text(s, M_L, Inches(6.66), CONTENT_W, Inches(0.34),
             [[("Verified: ",{'color':MUTED,'size':9,'bold':True,'font':HEAD}),
               ("SPF’s launch, leadership, DPIIT MoU and #100DesiDeepTechs drone track. Sarla’s membership and a dedicated SPF air-mobility vertical are not documented — engagement is a proposal to confirm.",{'color':MUTED,'size':9,'italic':True,'font':BODY})]], ls=1.2)
    footer(s, 10, TOTAL, "03 · WHAT WE WOULD BUILD")

# ============================================================= 11. PILOT
def pilot():
    s = new_slide(WHITE)
    std_header(s, "03  ·  What we would build",
               "A pilot in one accident-prone corridor —",
               "the proof of concept for both of us.",
               "Leading Indian eVTOL startups — Sarla among them — are at the frontier as government explores limited airspace expansion for medical transport. This is how we ride that wave together.")
    # sequence flow: 4 steps
    steps = [
        ("map-pinned","Index finds the corridor","A national-highway black-spot where ground response is structurally slow and preventable deaths cluster."),
        ("shield","Regulatory cover","Sandbox and corridor provisions via the DGCA AAM process and MoCA UAM consultation."),
        ("plane-takeoff","Sarla flies the missions","An IRSC-backed demonstration deploying Sarla’s medical eVTOL on real dispatches under clinical governance."),
        ("line-chart","Evidence, then scale","Time-saved, outcomes and cost per mission — the data that turns one corridor into a national case."),
    ]
    cw = Inches(2.83); gap = Inches(0.22); x0 = M_L; y0 = Inches(2.95); ch = Inches(3.05)
    for i,(ic,ti,body) in enumerate(steps):
        x = x0 + i*(cw+gap)
        rect(s, x, y0, cw, ch, INK_CARD, line=BORDER, rounded=True)
        text(s, x+Inches(0.28), y0+Inches(0.22), Inches(1.0), Inches(0.4), f"0{i+1}", font=HEAD, size=20, bold=True, color=BRAND)
        icon(s, ic, x+cw-Inches(0.68), y0+Inches(0.28), Inches(0.34), BRAND)
        text(s, x+Inches(0.28), y0+Inches(0.92), cw-Inches(0.56), Inches(0.7), ti, font=HEAD, size=12.5, bold=True, color=DARK, ls=1.12)
        text(s, x+Inches(0.28), y0+Inches(1.62), cw-Inches(0.56), Inches(1.3), body, font=BODY, size=10, color=MUTED, ls=1.38)
        if i < 3:
            icon(s, "chevron-right", x+cw+Inches(0.0), y0+ch/2-Inches(0.13), Inches(0.24), RGBColor(0xC0,0xBD,0xD6))
    # dual proof strip
    py = Inches(6.2)
    rect(s, M_L, py, CONTENT_W, Inches(0.5), BRAND_LITE, rounded=True)
    text(s, M_L+Inches(0.3), py+Inches(0.08), CONTENT_W-Inches(0.6), Inches(0.34),
         [[("For Sarla: the aircraft and the use case, proven on real missions.   ",{'color':DARK,'size':10.5,'font':BODY}),
           ("For India: evidence that aerial post-crash care saves lives — the case for a policy category.",{'color':BRAND,'size':10.5,'bold':True,'font':HEAD})]],
         anchor=MSO_ANCHOR.MIDDLE)
    footer(s, 11, TOTAL, "03 · WHAT WE WOULD BUILD")

# ============================================================= 12. ROLES
def roles():
    s = new_slide(WHITE)
    std_header(s, "04  ·  Structure & next steps",
               "Three roles, one independence clause —",
               "so the programme stays OEM-neutral.",
               "Clear lanes make the collaboration defensible to government and durable for you.")
    cards = [
        ("landmark","IRSC","Convener & facilitator","Council, ministry relationships and the first-responder training ecosystem. Chairs the programme; holds no commercial stake."),
        ("bar-chart-3","Crashfree India","Implementor · research & evidence","The Index, the white paper, corridor analytics and monitoring design. Builds and runs the evidence base."),
        ("plane-takeoff","Sarla Aviation","Funder & founding industry partner","Aircraft, certification-pathway and operational expertise; unrestricted funding; in time, a candidate demonstration platform."),
    ]
    cw = Inches(3.83); gap = Inches(0.22); x0 = M_L; y0 = Inches(2.72); ch = Inches(2.75)
    for i,(ic,org,role,body) in enumerate(cards):
        x = x0 + i*(cw+gap)
        rect(s, x, y0, cw, ch, INK_CARD, line=BORDER, rounded=True)
        circle(s, x+Inches(0.3), y0+Inches(0.32), Inches(0.66), BRAND_LITE)
        icon(s, ic, x+Inches(0.48), y0+Inches(0.5), Inches(0.3), BRAND)
        text(s, x+Inches(0.3), y0+Inches(1.18), cw-Inches(0.6), Inches(0.4), org, font=HEAD, size=16, bold=True, color=DARK)
        text(s, x+Inches(0.3), y0+Inches(1.6), cw-Inches(0.6), Inches(0.3), role, font=HEAD, size=10.5, bold=True, color=BRAND, tracking=0.6)
        text(s, x+Inches(0.3), y0+Inches(1.98), cw-Inches(0.6), Inches(0.7), body, font=BODY, size=10, color=MUTED, ls=1.36)
    # independence clause
    iy = Inches(5.68)
    rect(s, M_L, iy, CONTENT_W, Inches(0.92), BRAND, rounded=True)
    icon(s, "shield-check", M_L+Inches(0.35), iy+Inches(0.26), Inches(0.4), WHITE)
    text(s, M_L+Inches(1.0), iy+Inches(0.14), Inches(3.0), Inches(0.64),
         "Independence clause", font=HEAD, size=13, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
    vline(s, M_L+Inches(3.9), iy+Inches(0.2), Inches(0.52), color=LAV_DK)
    text(s, M_L+Inches(4.2), iy+Inches(0.14), CONTENT_W-Inches(4.55), Inches(0.64),
         "IRSC and Crashfree India retain the unqualified right to publish findings unfavourable to any partner, including Sarla. Written into the MoU.",
         font=BODY, size=11, color=WHITE, ls=1.35, anchor=MSO_ANCHOR.MIDDLE)
    footer(s, 12, TOTAL, "04 · STRUCTURE & NEXT STEPS")

# ============================================================= 13. STAKEHOLDERS (typographic chips)
def stakeholders(LOGOS):
    s = new_slide(WHITE)
    std_header(s, "04  ·  Structure & next steps",
               "The stakeholders to engage —",
               "and the lever each one holds.",
               "No single body can move this alone. The programme is designed to bring the right institutions to one table.")
    groups = [
        ("AVIATION","plane", [
            ("MoCA","Sets AAM policy; co-sponsors Sanjeevani"),
            ("DGCA","Certification, operating rules, crew licensing"),
            ("AAI / ATM","Airspace, corridors, approaches"),
        ]),
        ("HEALTH SYSTEM","heart-pulse", [
            ("MoHFW / NHM","Funds & guides state EMS; standards"),
            ("NHA","Ayushman Bharat; entitlement routes"),
            ("AIIMS Rishikesh","Only govt HEMS operating experience"),
        ]),
        ("ROAD SAFETY","triangle-alert", [
            ("MoRTH","Black-spot data; golden-hour policy"),
            ("NRSB","Statutory board; the Working Groups"),
            ("NHAI","Highway corridors; helipad access"),
            ("SaveLIFE Foundation","Post-crash care evidence base"),
        ]),
        ("INDUSTRY & POLICY","users", [
            ("Startup Policy Forum","Ecosystem voice; UAS/deep-tech track"),
            ("FICCI · CII","Industry convening forums"),
            ("Sarla Aviation","Founding industry partner; the aircraft"),
            ("IRDAI / insurers","Insurance precondition to a permit"),
        ]),
    ]
    x0 = M_L; y0 = Inches(2.6)
    gap = Inches(0.16)
    cw = (CONTENT_W - 3*gap) / 4
    for gi,(gname,gicon,rows) in enumerate(groups):
        x = x0 + gi*(cw+gap)
        # group header
        circle(s, x, y0, Inches(0.4), BRAND_LITE)
        icon(s, gicon, x+Inches(0.1), y0+Inches(0.1), Inches(0.2), BRAND)
        text(s, x+Inches(0.52), y0+Inches(0.02), cw-Inches(0.52), Inches(0.3), gname, font=HEAD, size=10, bold=True, color=BRAND, tracking=0.8, anchor=MSO_ANCHOR.MIDDLE)
        yy = y0+Inches(0.56)
        chip_h = Inches(0.74)
        for label,desc in rows:
            rect(s, x, yy, cw, chip_h, INK_CARD, line=BORDER, rounded=True)
            text(s, x+Inches(0.2), yy+Inches(0.11), cw-Inches(0.36), Inches(0.3), label, font=HEAD, size=11, bold=True, color=DARK, ls=1.0)
            text(s, x+Inches(0.2), yy+Inches(0.42), cw-Inches(0.36), Inches(0.3), desc, font=BODY, size=8.4, color=MUTED, ls=1.15)
            yy += chip_h+Inches(0.12)
    text(s, M_L, Inches(6.78), CONTENT_W, Inches(0.3),
         [[("Institutional roles are drawn from published mandates. Every affiliation must be confirmed before any approach. ",{'color':MUTED,'size':9,'italic':True,'font':BODY}),
           ("Logo slots are sized for real marks to be dropped in.",{'color':MUTED,'size':9,'italic':True,'font':BODY})]])
    footer(s, 13, TOTAL, "04 · STRUCTURE & NEXT STEPS")

# ============================================================= 14. NEXT ACTIONS
def next_actions():
    s = new_slide(WHITE)
    std_header(s, "04  ·  Structure & next steps",
               "Three immediate actions —",
               "small commitments, fast.",
               "Nothing here asks you to sign up to the whole programme. It asks you to start.")
    cards = [
        ("01","Working session","60 minutes, three parties. Align the structure, and receive Sarla’s 1/3/5-year objectives and free-service economics in writing.","calendar-clock"),
        ("02","Confirm the windows","Verify the NRSB Working-Group deadline (early August 2026) and the MoCA UAM consultation window — they sequence everything else.","alarm-clock"),
        ("03","MoU, then council","A light tripartite MoU, then the IRSC council presentation — framed as the national policy opportunity it is.","file-signature"),
    ]
    cw = Inches(3.83); gap = Inches(0.22); x0 = M_L; y0 = Inches(2.8); ch = Inches(3.0)
    for i,(num,ti,body,ic) in enumerate(cards):
        x = x0 + i*(cw+gap)
        rect(s, x, y0, cw, ch, INK_CARD, line=BORDER, rounded=True)
        rect(s, x, y0, Inches(1.0), Inches(0.62), BRAND, rounded=True)
        text(s, x, y0, Inches(1.0), Inches(0.62), num, font=HEAD, size=18, bold=True, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        icon(s, ic, x+cw-Inches(0.7), y0+Inches(0.16), Inches(0.34), BRAND)
        text(s, x+Inches(0.28), y0+Inches(0.95), cw-Inches(0.56), Inches(0.5), ti, font=HEAD, size=14, bold=True, color=DARK)
        text(s, x+Inches(0.28), y0+Inches(1.5), cw-Inches(0.56), Inches(1.4), body, font=BODY, size=10.5, color=MUTED, ls=1.42)
    text(s, M_L, Inches(6.35), CONTENT_W, Inches(0.4),
         [[("We can’t change the whole ecosystem in one programme — but we can plant the agenda, and make Sarla the reference case. ",{'color':DARK,'size':11,'font':BODY}),
           ("That starts with the working session.",{'color':BRAND,'size':11,'bold':True,'font':HEAD})]])
    footer(s, 14, TOTAL, "04 · STRUCTURE & NEXT STEPS")

# ============================================================= 15. APPENDIX DIVIDER
def appendix_divider():
    s = new_slide(BRAND)
    logo(s, M_L, Inches(0.6), Inches(2.3), dark=True)
    # giant glyph
    text(s, Inches(8.5), Inches(0.2), Inches(4.6), Inches(4.6), "04", font=HEAD, size=200, bold=True, color=LAV_DK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    eyebrow(s, M_L, Inches(3.0), "Appendix", color=LAV)
    text(s, M_L, Inches(3.4), Inches(8), Inches(1.8), "Evidence and\nsources", font=HEAD, size=52, bold=True, color=WHITE, ls=1.02)
    text(s, M_L, Inches(5.5), Inches(7.5), Inches(0.8),
         "The material behind the proposal — what is established, what is reported but unverified, and where each claim comes from.",
         font=BODY, size=13, color=LAV, italic=True, ls=1.4)
    rows = "Slide 16  Project Sanjeevani    ·    Slide 17  Regulatory position    ·    Slide 18  International benchmark    ·    Slide 19  Sources"
    text(s, M_L, Inches(6.7), Inches(12), Inches(0.3), rows, font=HEAD, size=9.5, bold=True, color=LAV, tracking=0.8)
    text(s, Inches(11.0), Inches(7.12), Inches(1.833), Inches(0.3), f"15 / {TOTAL}", font=HEAD, size=8.5, color=LAV, tracking=1.6, bold=True, align=PP_ALIGN.RIGHT)

# ============================================================= 16. SANJEEVANI DETAIL
def sanjeevani_detail():
    s = new_slide(WHITE)
    std_header(s, "04  ·  Appendix",
               "Project Sanjeevani — what is established,",
               "and what is reported but not yet verified.",
               "A joint initiative of MoCA, MoHFW and the Government of Uttarakhand, based at AIIMS Rishikesh. A helicopter HEMS service.")
    lx = M_L; rx = Inches(6.85); colw = Inches(5.75); y0 = Inches(2.72)
    text(s, lx, y0, colw, Inches(0.3), "ESTABLISHED FROM OFFICIAL SOURCES", font=HEAD, size=10, bold=True, color=SUCCESS, tracking=1.4)
    text(s, rx, y0, colw, Inches(0.3), "REPORTED — DO NOT QUOTE EXTERNALLY", font=HEAD, size=10, bold=True, color=WARNING, tracking=1.4)
    est = [
        ("Launched October 2024","Inaugurated at AIIMS Rishikesh, 29 October 2024."),
        ("A joint initiative","MoCA, MoHFW and Uttarakhand. Funding split not established."),
        ("Scoped as a pilot","MoCA’s EOI sought one helicopter for a limited period to test viability."),
        ("Free at point of use","Reported as free to the patient."),
    ]
    rep = [
        ("Mission & hours figures","60+ patients, 74+ flight hours, 23 road casualties appear in mid-2025 communications; not traced to a primary dataset."),
        ("Coverage claims","150 km radius, all 13 districts, 24-hour alerting, 30-mission monthly target — reported, not confirmed."),
        ("Current operational status","Present aircraft availability and any service interruption unconfirmed."),
        ("Effectiveness","No published clinical, safety or cost evaluation exists."),
    ]
    for col_x,data,col in [(lx,est,SUCCESS),(rx,rep,WARNING)]:
        yy = y0+Inches(0.42)
        for ti,body in data:
            rect(s, col_x, yy, colw, Inches(0.86), INK_CARD, line=BORDER, rounded=True)
            circle(s, col_x+Inches(0.22), yy+Inches(0.34), Inches(0.16), col)
            text(s, col_x+Inches(0.55), yy+Inches(0.12), colw-Inches(0.75), Inches(0.3), ti, font=HEAD, size=11, bold=True, color=DARK)
            text(s, col_x+Inches(0.55), yy+Inches(0.4), colw-Inches(0.75), Inches(0.4), body, font=BODY, size=9.3, color=MUTED, ls=1.28)
            yy += Inches(0.96)
    py = Inches(6.58)
    text(s, M_L, py, CONTENT_W, Inches(0.4),
         [[("The defensible statement:  ",{'color':BRAND,'size':10.5,'bold':True,'font':HEAD}),
           ("Sanjeevani shows a government-supported HEMS operation can be launched in India. Whether it saves lives, at what cost, remains to be evaluated — and it is a helicopter service, not an eVTOL one.",{'color':MUTED,'size':10.5,'italic':True,'font':BODY})]])
    footer(s, 16, TOTAL, "04 · APPENDIX")

# ============================================================= 17. REGULATORY POSITION
def regulatory():
    s = new_slide(WHITE)
    std_header(s, "04  ·  Appendix",
               "Regulatory position — aviation is documented,",
               "the clinical layer has no equivalent record.",
               "As at July 2026. Aviation components appear in India’s own ICAO submission; clinical components do not.")
    cols = [
        ("ISSUED", SUCCESS, [
            ("ADAC 01 of 2024","Vertiport design, operation & authorisation. 5 Sep 2024."),
            ("AEAC 01 of 2024","Type certification of VTOL-capable aircraft. 11 Sep 2024."),
            ("FCL 01 of 2025","Training & endorsement of the VCA rating. 30 Apr 2025."),
            ("Aeromedical rules","DGCA stretcher, oxygen, equipment & crew; NSOP permit required."),
        ]),
        ("UNDER DEVELOPMENT", WARNING, [
            ("Six AAM working groups","Vertiports, certification, licensing, permits, UTM, MRO."),
            ("Sandbox trials","Sites identified in Gujarat and Andhra Pradesh."),
            ("VCA corridors","Dynamic airspace — stated as proposed strategy, not operational."),
            ("Point-in-Space approach","India’s first PinS for helicopters approved 1 Jul 2026 — one procedure."),
        ]),
        ("NO EQUIVALENT RECORD", DANGER, [
            ("Clinical dispatch standards","No dispatch criteria, crew composition or equipment standard."),
            ("112 / 108 aerial integration","No national protocol identified in public material."),
            ("Entitlement & reimbursement","No national benefit package for emergency aerial transfer."),
            ("Clinical outcomes reporting","No standardised mission-and-outcome registry identified."),
        ]),
    ]
    cw = Inches(3.83); gap = Inches(0.22); x0 = M_L; y0 = Inches(2.72)
    for i,(hdr,col,rows) in enumerate(cols):
        x = x0 + i*(cw+gap)
        text(s, x, y0, cw, Inches(0.3), hdr, font=HEAD, size=9.5, bold=True, color=col, tracking=1.0)
        yy = y0+Inches(0.4)
        for ti,body in rows:
            rect(s, x, yy, cw, Inches(0.84), INK_CARD, line=BORDER, rounded=True)
            text(s, x+Inches(0.22), yy+Inches(0.1), cw-Inches(0.4), Inches(0.3), ti, font=HEAD, size=10.5, bold=True, color=DARK)
            text(s, x+Inches(0.22), yy+Inches(0.4), cw-Inches(0.4), Inches(0.42), body, font=BODY, size=8.8, color=MUTED, ls=1.2)
            yy += Inches(0.95)
    footer(s, 17, TOTAL, "04 · APPENDIX")

# ============================================================= 18. BENCHMARK
def benchmark(FLAGS):
    s = new_slide(WHITE)
    std_header(s, "04  ·  Appendix",
               "Four comparator systems,",
               "four different designs.",
               "India is shown for comparison, not as a fifth mature system. This describes system design only — not like-for-like volumes.")
    countries = [
        ("de","Germany","Non-profit operators (ADAC, DRF) under state tenders","Statutory health insurance, per-mission rates","State emergency control centres"),
        ("no","Norway","Ministry of Health via four regional health enterprises","State-funded within the health service","Regional EMCCs"),
        ("gb","United Kingdom","21 independent charities; NHS clinical governance","Charitable donation; Scotland NHS-funded","NHS ambulance trusts"),
        ("us","United States","Private, hospital-based & community operators","Mixed — Medicare, Medicaid, insurance, self-pay","State & county EMS agencies"),
        ("in","India","Non-scheduled operators; one Centre–state HEMS service","Case by case; no standard purchasing route","No verified national aerial dispatch protocol"),
    ]
    # table: header row + 5 rows
    x0 = M_L; y0 = Inches(2.72)
    labelw = Inches(2.7)
    coln = 5
    cw = (CONTENT_W - labelw) / coln
    headers = ["","Institutional owner","Funding model","Dispatch"]
    # Build as columns per country
    rowlabels = ["Institutional owner","Funding model","Dispatch"]
    # header row with flags + names
    hy = y0
    text(s, x0, hy, labelw, Inches(0.5), "", font=BODY, size=9)
    for i,(code,name,owner,fund,disp) in enumerate(countries):
        cx = x0+labelw+i*cw
        fp = FLAGS.get(code)
        if fp and os.path.exists(fp):
            img_fit(s, fp, cx+Inches(0.05), hy, Inches(0.4), Inches(0.3))
            text(s, cx+Inches(0.52), hy-Inches(0.02), cw-Inches(0.5), Inches(0.34), name, font=HEAD, size=9.5, bold=True, color=(BRAND if code=="in" else DARK), anchor=MSO_ANCHOR.MIDDLE)
        else:
            text(s, cx, hy, cw, Inches(0.34), name, font=HEAD, size=9.5, bold=True, color=(BRAND if code=="in" else DARK))
    hline(s, x0, hy+Inches(0.44), CONTENT_W, color=BORDER)
    data_by_row = [
        [c[2] for c in countries],
        [c[3] for c in countries],
        [c[4] for c in countries],
    ]
    ry = hy+Inches(0.6)
    for r,(rlabel,vals) in enumerate(zip(rowlabels,data_by_row)):
        text(s, x0, ry+Inches(0.05), labelw-Inches(0.2), Inches(0.6), rlabel, font=HEAD, size=10.5, bold=True, color=DARK)
        for i,v in enumerate(vals):
            cx = x0+labelw+i*cw
            text(s, cx, ry, cw-Inches(0.15), Inches(1.0), v, font=BODY, size=8.7, color=(BRAND if i==4 else MUTED), ls=1.22)
        ry += Inches(1.1)
        if r < 2: hline(s, x0, ry-Inches(0.18), CONTENT_W, color=BORDER)
    text(s, M_L, Inches(6.72), CONTENT_W, Inches(0.4),
         [[("Fleet and mission-volume figures are omitted: national counts use incompatible definitions, years and counting bases.",{'color':MUTED,'size':9,'italic':True,'font':BODY})]])
    footer(s, 18, TOTAL, "04 · APPENDIX")

# ============================================================= 19. SOURCES
def sources():
    s = new_slide(WHITE)
    std_header(s, "04  ·  Appendix",
               "Sources",
               None,
               "Numbered references used throughout. Retrieve each before external circulation. Stakeholder, NRSB and SPF details require re-confirmation immediately before any approach.")
    refs = [
        ("[1]","DGCA ADAC 01 of 2024 — Design, Operation & Authorization of Vertiports. 5 Sep 2024."),
        ("[2]","DGCA AEAC 01 of 2024 — Type Certification of VTOL-capable aircraft. 11 Sep 2024."),
        ("[3]","DGCA FCL 01 of 2025 — Training & endorsement of VCA rating. 30 Apr 2025."),
        ("[4]","ICAO Assembly 42nd Session, WP A42-WP/166 — ‘Advanced Air Mobility in India’, presented by India, 29 Jul 2025."),
        ("[5]","DGCA CAR Section 8, Series S, Part VII — Operation of Aeromedical Transportation."),
        ("[6]","AAI AIP (India) ENR 1.9 — ATFM exemption for urgent medical evacuation."),
        ("[7]","Ministry of Civil Aviation — EOI, HEMS at AIIMS Rishikesh."),
        ("[8]","Project Sanjeevani releases — Govt of Uttarakhand, 3 Dec 2025; PIB launch coverage, 29 Oct 2024."),
        ("[9]","Ministry of Civil Aviation — India’s first Point-in-Space approach for helicopters, 1 Jul 2026."),
        ("[10]","Cochrane Database of Systematic Reviews — HEMS for adults with major trauma (2015)."),
        ("[11]","National Road Safety Board — operationalisation of six Working Groups; call for expert participation, 2026."),
        ("[12]","Startup Policy Forum — public materials on membership and mobility/UAM policy positions, 2026."),
        ("[13]","International comparators — Air Ambulances UK (2026); FAA HAA data (2025); Norwegian & German HEMS structures."),
        ("[14]","Sarla Aviation correspondence with IRSC and Crashfree India, May–June 2026."),
    ]
    x0 = M_L; y0 = Inches(2.35); colw = Inches(5.9); gap = Inches(0.13)
    half = 7
    for i,(num,body) in enumerate(refs):
        col = 0 if i < half else 1
        row = i if i < half else i-half
        x = x0 + col*(colw+Inches(0.2))
        y = y0 + row*Inches(0.63)
        text(s, x, y, Inches(0.5), Inches(0.3), num, font=HEAD, size=9.5, bold=True, color=BRAND)
        text(s, x+Inches(0.5), y, colw-Inches(0.5), Inches(0.6), body, font=BODY, size=9.3, color=MUTED, ls=1.28)
    footer(s, 19, TOTAL, "04 · APPENDIX")

# ---- research-dependent data ----
SPF_FACTS = {
    "about": [
        ("building-2","A startup policy alliance","Launched December 2024, led by Shweta Rajpal Kohli; the bridge between founders and policymakers. Signed an MoU with DPIIT / Startup India."),
        ("cpu","A deep-tech & drone track","Its #100DesiDeepTechs cohort — with MeitY Startup Hub, Startup India and IIT Madras — explicitly spans Drones & Unmanned Aerial Systems, Space, EVs and Robotics."),
        ("users","A room regulators listen to","Members include Cars24, Razorpay, Groww and Swiggy, capped at ~100 high-signal startups — an industry voice with policy access."),
    ],
    "play": [
        ("Carry it as an ecosystem ask","A medical-eVTOL priority reads better from a startup coalition than from one company alone."),
        ("Enter via the UAS / deep-tech door","The #100DesiDeepTechs drone track and the Emerging-Tech council are the natural route for an air-mobility submission."),
        ("A three-part coalition","CFI evidence + SPF’s industry voice + Sarla’s aircraft = a case government can act on."),
    ],
    "note": "Verified: SPF’s launch, leadership, DPIIT MoU and the #100DesiDeepTechs drone/UAS track. Not yet documented — Sarla’s membership and any dedicated SPF air-mobility/EMS vertical; engagement here is a proposal to confirm.",
}

LOGOS = {}
FLAGS = {"de":"flags/de.png","no":"flags/no.png","gb":"flags/gb.png","us":"flags/us.png","in":"flags/in.png"}

def build():
    cover(); contents(); understanding(); value_add(); india_stands(); services()
    index_slide(); workstreams(); nrsb(); spf(SPF_FACTS); pilot(); roles()
    stakeholders(LOGOS); next_actions(); appendix_divider(); sanjeevani_detail()
    regulatory(); benchmark(FLAGS); sources()
    save("CFI_AerialEMS_Sarla_v7.pptx")
    print("saved CFI_AerialEMS_Sarla_v7.pptx with", len(prs.slides.__iter__.__self__._sldIdLst), "slides")

if __name__ == "__main__":
    build()
