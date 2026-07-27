# Aerial EMS — Crashfree India × Sarla Aviation deck

Partnership proposal deck, written from **Crashfree India → Sarla Aviation** point of view.
Reworked from the earlier IRSC-council draft (`v6`).

**Deliverable:** `CFI_AerialEMSIndia_SarlaProposal_v7_2026-07-27.pptx` (19 slides, 16:9, fonts embedded).

## Narrative arc
1. **Understanding & value** — read-back of what Sarla wants; what CFI can (and honestly cannot) add — "sow the seeds", don't claim to fix the whole ecosystem.
2. **The opportunity** — aviation stack advancing vs. post-crash-care stack absent; Sanjeevani is a *helicopter* HEMS precedent, **not** an eVTOL proof point.
3. **What we would build** — the India Post-Crash Care Index, five workstreams, the NRSB working-group play (join WG-5 + WG-3 jointly), the Startup Policy Forum coalition, and an IRSC-backed corridor pilot for Sarla's medical eVTOL.
4. **Structure & next steps** — roles (IRSC convener/facilitator, CFI implementor, Sarla funder) + independence clause; stakeholders to engage; three immediate actions.
5. **Appendix** — Sanjeevani detail, regulatory position, four-country benchmark, sources.

## Rebuild
```bash
cd build
python3 build_deck.py          # writes CFI_AerialEMS_Sarla_v7.pptx
python3 audit.py               # metric QA: geometry bounds + real-font text-fit
python3 embed_fonts.py CFI_AerialEMS_Sarla_v7.pptx   # embed Montserrat + Geist
```
Requires Montserrat + Geist TTFs in `~/.fonts`, `lucide-static` (npm), and `python-pptx`, `Pillow`, `cairosvg`, `defusedxml`.

## Notes on verification (per CFI honesty rule)
- **Stakeholder logos** could not be downloaded — the sandbox egress policy blocks all logo sources (Wikimedia, CDNs). Stakeholders are shown as typographic chips; logo slots are sized for real marks to be dropped in later.
- **NRSB working-group titles/chairs** come from the NRSB call-for-participation screenshot; the six-WG breakdown is not independently web-documented. NRSB's statutory basis (MV Act s.215B; Rules 2025) and its post-crash-care + future-mobility remit are verified.
- **Startup Policy Forum**: launch, leadership, DPIIT MoU and the #100DesiDeepTechs drone/UAS track are verified. Sarla's SPF membership and a dedicated SPF air-mobility/EMS vertical are **not** documented — the SPF engagement is a proposal to confirm.
- **Sarla facts** used (Shunya eVTOL, free air-ambulance ambition, Aster DM / Blue Dot / Aeromed / Urban Air Port partnerships, IndiGo Ventures) are from public reporting.
