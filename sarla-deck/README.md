# Aerial EMS — Crashfree India × Sarla Aviation deck

Partnership proposal deck, written from **Crashfree India → Sarla Aviation** point of view.

**Deliverable:** `CFI_AerialEMSIndia_SarlaProposal_v8_2026-07-30.pptx` (20 slides, 16:9, fonts embedded).
A `_no-embedded-fonts` fallback is produced by the same build for maximum importer compatibility.

## What changed in v8 (client feedback)
- **Pilot is certification-first.** No promise of real patient missions. A gated sequence — desktop feasibility → simulated missions → non-patient flight trials → **certification gate** → medically-governed demonstration. A corridor pilot measures dispatch feasibility, time saved, reliability, cost, safety and mission suitability; it cannot show "lives saved" (Cochrane).
- **Facts corrected:** post-crash care "fragmented", not "barely exists"; Sanjeevani a *precedent*, not a clinical template; "no publicly documented national HEMS framework"; HEMS "often weather-constrained; Sanjeevani scoped sunrise-to-sunset"; "no civil-certified eVTOL identified (verify with DGCA)".
- **Index reframed:** WHO Pillar 5 is a policy framework, not the ranking method; a **state maturity assessment, not a league table**; "high-fatality, high-transfer-delay clusters", not "preventable-fatality black-spots"; a cluster is not automatically a corridor; the analysis "identifies where aerial response warrants feasibility assessment" and must be able to conclude a platform is *not* viable.
- **NRSB:** framed as a pre-existing channel CFI already engages independently (WG-2, WG-5); Sarla contributes disclosed technical inputs only; WG names/deadline sourced to the NRSB invitation, not a public notice.
- **SPF:** verified facts only; engagement is exploratory and the evidence work does not depend on it.
- **Governance restored:** the eight conflict-of-interest controls, a governance diagram (funder → firewall → implementor → independent chair), and the right to publish.
- **Design:** repeated card grids replaced with a regulatory timeline, an evidence-to-decision flow, an index data-method slide, a gated pilot pathway and a governance diagram; copy cut ~30%; AI/sales phrasing and production text removed.
- **Export fix:** all shape coordinates coerced to integer EMU (float EMUs were tripping strict importers and dropping slides). Verified: 20 slides survive a python-pptx round-trip.

## Rebuild
```bash
cd build
python3 build_deck.py        # writes CFI_AerialEMS_Sarla_v8.pptx (20 slides)
python3 audit.py             # metric QA: geometry bounds + real-font text-fit
python3 embed_fonts.py CFI_AerialEMS_Sarla_v8.pptx   # embed Montserrat + Geist
```

## Verification (CFI honesty rule)
Slide 19 lists every load-bearing claim still to confirm before external circulation: NRSB working-group
details, certified-eVTOL status (DGCA), any MoCA UAM consultation window, Sanjeevani figures/status, and
SPF membership. The "airspace expansion for medical transport" claim was **removed** pending an official source.

## Known environment limitation
LibreOffice could not render in the build sandbox (broken type-detection subsystem), so visual QA was done by
a metric auditor (geometry bounds + real-font text-width/wrap measurement) rather than pixel inspection.
Stakeholder logos could not be fetched (egress policy blocks all logo hosts); stakeholders are shown as
typographic chips.
