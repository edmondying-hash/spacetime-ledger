---
title: "Space-Ledger explainer videos: inventory and redo plan"
subtitle: "For Edmond's review. Planning only: no renders, no YouTube changes, no repo changes."
---

**Prepared 2026-11-28 (ET).** Source of truth: `edmondying-hash/spacetime-ledger` at commit `5be794ae` (paper `space-ledger-v2.md` / `.pdf`, 86 pages; `CURRENT_STATUS_20261128.md`). The repo was cloned read-only; nothing was pushed, and nothing on YouTube was touched.

# 1. Summary

**What I found.** The channel has 31 public videos. 15 of them are Space-Ledger explainer or illustration videos made from the paper, 14 are the separate BCC toy-model series (playlist PLIGgzqwX__Dc), and 2 are Manim clips. The repo's `video/` folder holds 19 explainer-type items (E1 to E19 below), of which four have no public match on the channel: the 37-minute long explainer, and the Higgs, expansion and light-slowing illustrations. They are probably private or unlisted: the playlist "The Quantized Space-Ledger" shows 8 unavailable entries I cannot identify from outside.

**Verdict per video** (details in sections 3 and 4):

| Verdict | Videos |
|---|---|
| **Redo (content is stale)** | Long explainer v3 (37:09, narrated from the 73-page paper of 29 Oct). 11 of its 12 chapters need at least a sentence, number or label changed, and the information-cap chapter (ch. 6) must be replaced. |
| **Patch and re-render (small, mechanical)** | Bell theorem, Sec. 3.3 collapse, Sec. 3.5 arrow of time, Sec. 6.9 tunnelling (on-screen "1 tick ≈ 5.4×10⁻⁴⁴ s" is now 0.571 t_P ≈ 3.1×10⁻⁴⁴ s); light-slowing, Cassini and light-bend (the paper now says the slowdown is a distant-observer delay and that light measured locally still moves at c); photon-in-lattice (check packet speed visual; caption and description wording) |
| **Keep as is (checked against the paper, no conflict)** | Short explainer v4 (3:25), delayed choice, double slit, three slit, Bell inequality, Higgs ripple, expansion, three bodies, OP2 collapse v3, GR vs BCC lensing v2. Each has optional touch-ups only. |
| **Toy-model suite (14 videos)** | Not explainers. Listed for your scope decision (section 5). |

**The two known fixes.**

1. *Light-speed wording.* The phrase "one cell per tick" was the README's description of the photon video ("a wave packet advancing one cell per tick"), already replaced in README at `5be794a`. The same idea is still in the long explainer: subtitle lines 247-255 ("nothing advances more than one node per tick. That gives a client-side speed limit of c equals a over tau") with the on-screen "c = a/τ = ℓ_Pl/t_Pl" slide, and line 395 ("A massless excitation hops one node per tick and travels at exactly c"). The exact string "one cell per tick" appears in no script or subtitle file. The photon video itself probably still shows the old behaviour (I could not check the animation code); its YouTube description says "pattern handed from cell to cell".
2. *Shared mixing budget (Sec. 6.2)* affects only the long explainer's mass chapter, and only if you want it mentioned. No existing video uses the four-component rule. Numbers that come out of the budget (massive walkers slightly slower than massless ones) depend on b, so they wait.

**Not on your list but found.** Two real conflicts between old video text and the current paper: (a) the long explainer says the paper "remains neutral among interpretations, such as Copenhagen and many-worlds"; the paper now says "The model is not neutral among interpretations" and sits closest to a hidden-ledger (Bohm-like or relational) reading (Sec. 3.3). (b) The long explainer's information-cap chapter (Bekenstein-Hawking, 0.36 bits per Planck area, 2.2 bits per cubic node) rests on targets the paper dropped on 5 Nov (`c3acbef`).

**What waits on spacetime's three open items** (section 6): numbers for massive-walker speed shift (b), figure slides (if the "two loose pngs" are paper figures), and any wording that would say the Born rule is derived (S1 stays open, so videos keep "postulate; energy-share read assumed").

**Questions for you** are in section 8. The most important: is the toy-model suite out of scope, do you want the long explainer shortened as well as corrected, and how do you want fixes published (new upload, replace, or description-only).

# 2. How I did this

* Pinned the paper to `5be794ae` and used `git log` to see what changed since each video was made. Sections of the paper that have **not changed since 3 Nov** (so videos built on them are unaffected): 3.1, 3.2, 3.5, 4 (delayed choice), 5.1, 5.3, 5.4, 6.8, 6.9 (tunnelling), 6.10 (Higgs), 6.20, 7.1, 7.5, 7.7. Sections that changed a lot: 5.5 (22 sentences), 6.1 (17), 6.2 (92), 6.4 (26), 6.11, 6.12, 6.18, 7.8, 9.
* Section illustration videos have **no narration** (I ran speech detection on all 15: none; they carry synthesized sound only), so their full content is their on-screen text. I read it by OCR on a frame every 2 s. The short explainer (every 4 s) and long explainer (every 20 s, plus the narration script PDF and the 1,811-line `.srt`) were read the same way.
* Channel inventory: public channel page, the channel's RSS feed and public video pages (title, length, date, description). Matching YouTube videos to repo files is by title, date and exact length; I mark it "inferred".
* Limits: render scripts exist in the repo only for lensing, OP2 and mercury, so for the other videos I could not check how the animation is built (for example how fast the photon packet moves). Figure PNGs used in the paper are not in the repo (only embedded in the PDF).

**Production standards for every redo** (your standing preferences): stripped down with nuance left in the paper; dark style; channel X / nested-circles watermark; no Shorts; synthesized sound only; toy models labelled as toy models; hand-set values never called "predicted".

# 3. Inventory

"YT len" is YouTube's length in seconds, from the channel metadata. "Repo len" is the file in `video/`. All 17 matches are **inferred** by length, title and date.

| # | Video (YouTube title) | YouTube id | Published | YT len | Repo source | Repo len | Verdict |
|---|---|---|---|---|---|---|---|
| E1 | The Quantized Space-Ledger, Explained | [LS9CcIY-Vsk](https://youtu.be/LS9CcIY-Vsk) | 2026-11-04 | 205 s | `video/space_ledger_explainer_v4.mp4`, `space_ledger_script_v2.pdf` (v2 and v3 are older drafts, unpublished) | 205.3 s | Keep (optional touch-ups) |
| E2 | Long explainer (no public match found) | not found | n/a | n/a | `video/space_ledger_long_v3.mp4`, `space_ledger_long_v3_script.pdf`, `space_ledger_long_v3.srt` | 2229.4 s (37:09) | **Redo** |
| E3 | How a Photon Moves Through a Lattice of Space | [k8QtwZfWCCk](https://youtu.be/k8QtwZfWCCk) | 2026-11-01 | 38 s | `video/bcc_photon_illustration.mp4` | 38.0 s | Patch (check visual) |
| E4 | Expansion between galaxies (no public match) | not found | n/a | n/a | `video/expansion_between_galaxies.mp4` | 32.0 s | Keep |
| E5 | Higgs boson as a ripple (no public match) | not found | n/a | n/a | `video/higgs_ripple.mp4` | 30.0 s | Keep |
| E6 | Light slowing, three panes (no public match) | not found | n/a | n/a | `video/light_slowing.mp4` | 42.0 s | **Patch before any publish** |
| E7 | Cassini Radio Signal Delay Near the Sun (Shapiro Delay) | [G36dtMsh5UU](https://youtu.be/G36dtMsh5UU) | 2026-11-01 | 42 s | `video/cassini_delay.mp4` | 42.0 s | Patch (wording) |
| E8 | Light bends from node congestion | [M6qappv3EcA](https://youtu.be/M6qappv3EcA) | 2026-11-05 | 80 s | `video/light_bend_from_congestion.mp4` (720p) | 80.0 s | Patch (one line) |
| E9 | Delayed-Choice Quantum Eraser, Shown Step by Step | [guVQa4xxM2w](https://youtu.be/guVQa4xxM2w) | 2026-11-01 | 45 s | `video/delayed_choice.mp4` | 45.0 s | Keep |
| E10 | Bell's Theorem: Two Photons, One Record | [1EXK3BNI3bY](https://youtu.be/1EXK3BNI3bY) | 2026-11-02 | 54 s | `video/bell_theorem.mp4` | 54.0 s | Patch (tick, naming) |
| E11 | Bell Inequality: 25% vs the 33% Local Limit | [H57lLI5HtVM](https://youtu.be/H57lLI5HtVM) | 2026-11-03 | 56 s | `video/bell_inequality.mp4` | 56.0 s | Keep (naming optional) |
| E12 | Double Slit, One Photon at a Time | [qfZbLgipod4](https://youtu.be/qfZbLgipod4) | 2026-11-03 | 82 s | `video/double_slit.mp4` | 82.0 s | Keep |
| E13 | Three Slits, Three Polarizers | [543r7gsiN1g](https://youtu.be/543r7gsiN1g) | 2026-11-03 | 44 s | `video/three_slit.mp4` | 44.0 s | Keep |
| E14 | Why Light Arrives as a Click (Sec. 3.3) | [YXex2b4MpVY](https://youtu.be/YXex2b4MpVY) | 2026-11-03 | 45 s | `video/sec33_collapse.mp4` | 45.0 s | Patch (tick) |
| E15 | The Arrow of Time as a Growing Record (Sec. 3.5) | [iqiyiKiIFr8](https://youtu.be/iqiyiKiIFr8) | 2026-11-03 | 35 s | `video/sec35_arrow.mp4` | 35.0 s | Patch (tick) |
| E16 | Quantum Tunneling: One Click in Two Million (Sec. 6.9) | [HjxBsqA6s5w](https://youtu.be/HjxBsqA6s5w) | 2026-11-03 | 45 s | `video/sec69_tunnel.mp4` | 45.0 s | Patch (tick) |
| E17 | Three Bodies on the Ledger Grid: Figure-8 vs Newton | [-N9L15waELo](https://youtu.be/-N9L15waELo) | 2026-11-03 | 90 s | `video/threebody.mp4` | 90.0 s | Keep |
| E18 | Inward collapse in a toy model (revised) | [HE-1zhp30KA](https://youtu.be/HE-1zhp30KA) | 2026-11-06 | 38 s | `video/op2_collapse/op2_collapse_v3.mp4` (v2 older) | 38.0 s | Keep |
| E19 | Light bending: GR geometry vs a proposed BCC congestion idea | [BF5XGh0hO3w](https://youtu.be/BF5XGh0hO3w) | 2026-11-09 | 38 s | `video/gr_vs_bcc_lensing/lensing_comparison_v2.mp4` | 38.0 s | Keep |

**Not matched.** The playlist "The Quantized Space-Ledger" (PLYaDUgnD2-dg) holds 15 public items from the list above plus 8 entries YouTube shows as unavailable (ids `-5pvXsBDQX0`, `NFYDBeANuCY`, `q_QJ1F_BAmM`, `zMCnsgftlHs`, `tpQ68Y2CkGc`, `u7GiCbi3w9o`, `rqXrREG0Gv0`, `ESdyIBATCF4`). They are private, unlisted-and-removed or deleted. Four of them may be the long explainer, Higgs, expansion and light-slowing, and others may be older drafts, but I cannot confirm that from outside; your YouTube Studio would show.

**Also on the channel, not in either playlist** (not explainers): [MAsve6q_Yg8](https://youtu.be/MAsve6q_Yg8) "3D BCC Spacetime Lattice: Zero-Knob Baryogenesis & 0++ Glueball Mass Gap (Manim 3D)" (9 s) and [YLDy-Pr0h34](https://youtu.be/YLDy-Pr0h34) "Quantum Measurement as Lazy Evaluation: Two-Cone Pascal Handshake (Manim Simulation)" (10 s). See question 8 for a wording issue in the first.

# 4. Per-video change lists

Legend. **R** = contradicts the current paper, fix before reuse. **U** = number, name or section drift. **O** = optional. Paper references are to `space-ledger-v2.md` at `5be794ae`. "srt N" is a line in `space_ledger_long_v3.srt`; times are narration timestamps.

## E2. Long explainer v3 (37:09): REDO

Built from the **73-page** paper of 29 Oct (script header: "file updated Oct 29, 2026"). The paper is now 86 pages. Chapters 2 and 7 have no changes, and chapter 8 only slide labels. Changes by chapter:

| Script time (srt line) | Old (quote) | New wording or action | Paper § | Class |
|------------|------------------------------|------------------------------------------|----------|--------|
| 0:00 intro (srt 11) | "current, revised seventy-three page version" | "the current 86-page version" | title page | U |
| 1:55 Two layers (srt 119) | server "operates at a scale approaching zero length, the Planck regime" | "The server operates below ℓ_P: it has no position or size a client can resolve; distance is defined only between nodes, and ℓ_P is the shortest distance a client can measure." | 1.1 (rewritten 1 Nov, `e62db04`) | U |
| 2:32 Why discreteness (srt 151) | first of three lines is black-hole entropy "S equals k A over four l P squared ... caps the information in a region by its boundary area" | Drop the entropy line (keep UV divergences and the operational limit), because the paper no longer treats the Bekenstein-Hawking bound as a target. | 1.2, `c3acbef` | R |
| 3:43 Organized grid (srt 219-227) | "A random, causal-set-like network is kept as a fallback if boost invariance requires it." Also "On this cubic test grid ... 0.997" | Delete the fallback sentence (paper: removed 4 Nov, `0f71587`; Sec. 7.3 is now "Approximate Lorentz Invariance on the Rigid BCC Grid"). Say clearly that 0.997 is a **simple-cubic illustration, not the BCC grid** (Fig. 6 caption says so). | 1.2, 6.1, 7.3 | R |
| 4:18 Speed limit (srt 247-255) and slide | "nothing advances more than one node per tick. That gives a client-side speed limit of c equals a over tau, which matches the Planck length over the Planck time by construction." Slide: "c = a/τ = ℓ_Pl/t_Pl" | "Nothing advances more than one node per tick. That hop limit depends on direction (about 1.01c along the cube axes, about 1.75c along the corner links), and is hidden from clients. The light speed the update rule realises is c, inside that limit, and the tick is about 0.57 Planck times." Slide: "c realised inside a direction-dependent hop limit of one node per tick". | 6.1 (tick τ = (c₀/√3)t_P, `14f4612`) | **R** |
| 6:53 Mass as per-hop (srt 395-400) | "A massless excitation hops one node per tick and travels at exactly c. A massive one zigzags, so each hop is still at c, but the average drift is slower." | "A massless excitation travels at the realised light speed c, inside a direction-dependent hop limit of one node per tick (Sec. 6.1). A massive one zigzags, so its average drift is slower." The "each hop is still at c" clause holds only for the one-dimensional toy, so drop it. | 6.1, 6.2 | **R** (your fix 1) |
| 7:27 Update rule | "sine theta equals m c squared tau over h-bar" (1D two-component rule) | Still true for the 1D toy; say "in one dimension". Optional one-line pointer to the four-component node: mass and Wilson mixing share one budget per cycle, φ_eff = φ₀ − ½ arcsin m (shared budget). | 6.2 | O (budget) |
| 8:04 Hardware picture | "an amplitude moves at most one core per tick" and the 300-tick numbers | Still in the paper as the 1D toy (Fig. 7): keep. | 6.2 | none |
| 8:49 Speed vs mass | "deviations would appear at order E over the Planck energy or higher, depending on the graph" | Say what the paper says now: a single-handed BCC step has a linear term that GRB data exclude; the alternating-handedness rule cancels it, leaving a quadratic effect. | 6.15, 7.8 | U |
| 11:21 Step 2: read-out | read-out "samples, locks and returns" with Born probability | Use the paper's three verbs, sample, lock, continue, and add: "the lock is client-side bookkeeping; the ledger's update rule is unchanged." With the energy-share read assumed, the squared weights follow by construction; deriving that read is S1. | 3.3, 8.1, S1, S7 | U |
| 13:49 Caveat (srt 727) | "the paper remains neutral among interpretations, such as Copenhagen and many-worlds" | "The paper takes a stance: one global ledger that always evolves unitarily; definite outcomes exist only in client records; closest to a hidden-ledger (Bohm-like or relational) reading. The price is a preferred ordering of spacelike reads (open, S2)." | 3.3 Interpretive stance | **R** |
| 14:21 Query-rate limits (srt 759) | "at most one update per Planck time, about ten to the forty-three per second" | "at most one update per tick, τ ≈ 0.571 t_P ≈ 3.1×10⁻⁴⁴ s, about 3×10⁴³ per second" | 3.4 | U |
| 14:49 Pointer interface (srt 783) | read "computes the odds, locks the attribute for the whole set, and returns plus or minus one" | "`read(a, i, basis, setting)` runs on the server, computes the odds and returns ±1; the client locks that value in its own record." Add one line: entanglement is created only by an explicit `entangle()` call, never by the update rule. | 5.5 | U |
| 15:23 / 16:03 Toy Bell test | CHSH about 2.82, cos² odds put in by hand | Still true for this toy. Optional: the four-component node reaches CHSH 2.8284271 with no cos² coded, the energy-share read assumed ("holds by construction"). | 5.5, 8.1, S7 | O |
| 16:23 to 18:58 Chapter 6, info cap (srt 863-) | "Bekenstein-Hawking ... about 0.36 bits per Planck area ... about 2.2 bits ... each node can carry at most about 2.2 over N independent bits ... consistent with holography" | **Replace the chapter** (keep the "network as a tensor" opening). Paper Sec. 6.5 now has two statements: a finite processing rate (Margolus-Levitin), and a toy on the 8-cable BCC grid where shared classical information follows the crossing-cable count, not volume (linear fit R² 0.999 vs 0.93 against node count; 1 bit per tick per cable). Caveats the video must carry: classical mutual information, SNR = 1 choice, small grids, nonlinear case unconfirmed. | 6.5 (`c3acbef`) | **R** |
| 22:51 / 23:50 Chapter 8 slide labels | "paper Fig. 12", "paper Fig. 13" | Figs. 15 (Binder) and 16 (homing). Numbers (κ_c etc.) were not re-checked line by line; recheck against Sec. 6.10 before render. | 6.10 | U |
| 25:32 Rigid nodes | "the metric can be read as a refractive index ... n of r" | Add: "c/n is the speed a distant observer infers (a coordinate delay); light measured locally still moves at c." | 6.12 | R |
| 26:02 Planck bookkeeping (srt 1295-1299) | "about 3.3 times ten to the 131 Planck-scale nodes ... 2.7 times ten to the minus ninety-four Planck masses per node" | "Volume about 3.3×10¹³¹ ℓ_P³, which holds about 4.3×10¹³¹ BCC nodes (node volume 0.770 ℓ_P³); mean workload about 2.1×10⁻⁹⁴ m_P per node." | 6.12 | U |
| 26:25 Solar deflection (srt 1331) | "The factor of two ... is still to be derived from an explicit node rule; that is open problem twenty." Slide: "paper Fig. 15, Sec. 6.14" | "A load-first link rule gives the factor of two at toy level (open problem 7); still not derived from the full node rule." Slide: **Sec. 6.12, Fig. 18**. 1.751 arcsec and 10⁻⁹ unchanged. Optionally: clock slowdown alone gives half (0.875″). | 6.12, OP 7 | R/U |
| 26:59 Mercury | "Section 6.14 ... Fig. 17"; "gamma and beta were inserted" | **Sec. 6.12 worked example, Fig. 20.** The paper still carries the "borrowed PPN" caveat for the node-summed version; 42.98″ is the figure's reference line. | 6.12 | U |
| 27:31 Clock relay (srt 1371-1383) | "Section 6.18 ... 42.91 arc seconds ... beta reaching 0.9992 ... Gamma equals one is still assumed, not derived" | **Sec. 6.13.** 42.91″ is still in the paper (as the orbit-integration value; the relay gives 42.98″, β = 1.000, γ = 1.000). Replace the last sentence: "γ = 1 and β = 1 now come from the load-first link rule at toy level, not from a full node rule (open problems 7, 8)." | 6.12, 6.13, OP 7, 8 | U/R |
| 28:12 Hiding the rest frame | "paper Fig. 19, Sec. 6.15"; "Waves on a cubic lattice slow by a direction-dependent amount of order k a squared" | **Sec. 6.4**, Figs. 12-13 (confirm which; the old Fig. 19 number now belongs to the light-bending wave toy). Say "simple cubic lattice"; on the BCC grid the coefficient is (kℓ)²/18 (wave rule) or 2/9 (Dirac rule), axis fastest. | 6.4 | U/R |
| 28:47 New constraint | "fall off as the pattern size over the spacing, to the minus two ... below about 10⁻³⁰" | Not re-verified against the changed 6.4 text: check before render. | 6.4 | check |
| 30:05 Node saturation (srt 1471-1487) | "Section 6.17 ... about one Planck mass ... about 842 over the Planck length to the fourth" | **Sec. 6.18.** K_max ≈ 1421/ℓ_P⁴ (=144π²/ℓ_P⁴, counted per BCC node of 0.770 ℓ_P³); R_min = ℓ_P (M/(√3π m_P))^{1/3}. "Planck-mass cap" (m ≤ m_P) is still the placeholder; the recommended form is the frame-independent curvature cap. | 6.18 (`b999627`, `803fb27`) | **R** |
| 30:36 Curvature levels off (srt 1499-1511) | "paper Fig. 20"; "4.5 times ten to the minus twenty-three metres for the Sun"; change "around ten to the minus ninety-three"; "horizon forms only above about 0.17 Planck masses, about four times ten to the minus nine kilograms" | **Fig. 21**; Sun 4.1×10⁻²³ m; change about 4×10⁻⁹⁴; minimum horizon mass about 0.15 m_P ≈ 3.3×10⁻⁹ kg. | 6.18 | **R** |
| 32:38 Quadratic, not linear (srt 1599-1611) | "one eighth of E over the Planck energy, squared, times a direction factor ... 31 GeV ... 8.1 times ten to the minus 37 along an axis ... a random, causal-set-like network remains a fallback" | Those figures are the **simple-cubic** formula. For the BCC grid: speed difference between axis and diagonal of (E/E_P)²/18 (wave rule) or (2/9)(E/E_P)² (Dirac rule), axis fastest. Delete the causal-set fallback. | 6.1, 6.4, 6.15, 7.8 | **R** |
| 33:16 Gravity-mediated entanglement | "The revision names an accessible test" | Sec. 7.4 is now titled a consistency check; under the explicit-call design the entangling call must be named, which is open. | 7.4 | U |
| 34:25 Frequency ceiling (srt 1675-1679) | "clock rate of about 1.85 times ten to the forty-three hertz, and a ceiling near nine times ten to the forty-two hertz" | f_tick = 1/τ ≈ 3.2×10⁴³ Hz; f_max ≈ 1/2τ ≈ 1.6×10⁴³ Hz; E_max ≈ 5.5 E_P ≈ 7×10¹⁹ GeV, "of order, not exactly" (direction-dependent zone boundary). | 7.6 | U |
| 34:59 Open problems (srt 1703) | "The list of open problems has grown to twenty-seven." Also 35:29: "deriving the factor of two ... and beta and gamma ... from one node rule" | Now 19 client-side plus 7 server-side (S1-S7) = 26. Factor of two, β, γ are "addressed at toy level" (OP 7, 8); Born odds are "reproduced, not derived" (S7). | 9 | U |

Section numbers in the old script are the 29 Oct numbering; the current ones are listed in Appendix A.

**Chapter-level effort.** Chapters with at least one change: intro, 1, 3, 4, 5, 6 (replace), 8 (labels), 9, 10, 11, 12. No change found in ch. 2 (photoelectric), 7 (Higgs vs boson) or the outro. Most changes are one sentence or one number. Narration is TTS (en-US-AndrewNeural, per the script header), so changed cues can be re-voiced and the affected chapters re-rendered, and subtitles regenerate from the new script. Figure slides: re-extract from the 86-page PDF, or wait for spacetime's final PNGs (see section 6).

**Depends on open items:** see section 6 (b for any massive-walker speed number, slide choices that reuse paper figures, S1 wording).

## E1. Short explainer v4 (3:25, LS9CcIY-Vsk): KEEP, optional touch-ups

I found **no conflict** between its narration (script v2) and the paper. Checked and still true: finite workload cap, decoherence plus postulated read-out, alternative read-out rules fail the three tests (Table 6), CHSH about 2.82 with odds put in by hand, Mercury about 43 arcsec per century, finite black-hole core, Fermi/LHAASO disfavour a naive grid, constant dark energy, "Open: derive the Born read-out rule" (S1).

Optional: (1) opening and "Client and Server" scenes draw the nodes as a **square grid** while the paper's grid is BCC with 8 links, so redraw or label "schematic"; (2) the photon video's description (not E1's) says "cells"; E1 itself uses "nodes", so no change; (3) the frequency-ceiling line on screen says "~ Planck energy", and the paper says about 5.5 E_P, "of order"; and "at most about one Planck mass of workload" (2:28) is the placeholder cap, with the recommended form a frame-independent curvature cap (Sec. 6.18); (4) refresh the two paper figures (CHSH, Mercury) from the 86-page PDF if the caption "figure from the revised paper" should match the current build. Older drafts v2 and v3 in `video/` are superseded.

## E3. Photon in a lattice (38 s, k8QtwZfWCCk): PATCH

* "One cell per tick" was the README's description of what the animation shows ("a wave packet advancing one cell per tick"); the README was fixed at `5be794a`, so the video itself probably still depicts it (new: "a wave packet advancing at the realised light speed c (inside a direction-dependent hop limit of one node per tick; Sec. 6.1)"). **YouTube description still says**: "a body-centered cubic (BCC) lattice of space cells ... a pattern handed from cell to cell" → use "nodes" and the same Sec. 6.1 sentence.
* On-screen text has a tick counter (tick = 3 to 129) and "bend exaggerated (real ~1.75 arcsec)". No speed claim. **Check the visual:** on a BCC grid one link per tick along a body diagonal is ℓ_P/τ ≈ 1.75c, so the packet front must not be drawn advancing one link per tick as if that were c. I cannot check this without the render script (not in the repo).

## E6. Light slowing (42 s, not public): PATCH BEFORE ANY PUBLISH

| Old (on screen) | Conflict | New wording | § |
|---|---|---|---|
| "Neutron star surface: ~0.6c ... nodes tick slower under load (server side)" | Paper: "c/n is the speed a distant observer infers (a coordinate delay); light measured locally still moves at c." The 0.6c figure and the neutron-star case are not in the paper; check the source of 0.6. | "appears about 0.6c to a distant observer; measured locally, light still moves at c" | 6.12 (also 6.1) |

Water and glass panes (re-radiating atoms, prism colours) are standard physics and need no change.

## E7. Cassini (42 s, G36dtMsh5UU): PATCH (wording)

* On screen: "Ledger model: loaded nodes near the Sun tick slower. A signal crossing slow-ticking links arrives later (Shapiro delay)". The paper's account needs two parts: slower clocks **plus an equal extra routing cost per link**, seen by a distant observer; "why the two contributions are equal is addressed, conditionally" (load-first link priority, OP 7). New: "Loaded nodes tick slower and each hop costs more, so a distant observer sees the signal arrive later (locally light still moves at c)."
* YouTube description: "This animation shows the signal slowing as it passes close to the Sun and speeding up as it leaves" → "arriving later".
* Numbers still match the paper: γ − 1 = (0.4 ± 1.3)×10⁻⁵ from the lattice sim vs Cassini (2.1 ± 2.3)×10⁻⁵ (Sec. 6.13 precision test).

## E8. Light bends from node congestion (80 s, M6qappv3EcA): PATCH (one line)

On screen the story is "Busy nodes slow the ticks ... the path leans toward the hot region". Paper: clock slowdown alone gives the Newtonian half (0.875 arcsec for the Sun); adding an equal routing cost per hop gives the full 1.751 (Sec. 6.12, OP 7). Add one line. The 1/b falloff and "Rigid grid. Congestion, not bent geometry" are consistent. The animation uses a square-grid toy; keep the "schematic" label. (O)

## E10, E14, E15, E16. Tick constant (Bell theorem, Sec. 3.3, Sec. 3.5, Sec. 6.9): PATCH

| Video | Old on screen / description | New | § |
|---|---|---|---|
| E10 Bell theorem (also on scenes 1 and 5) | "1 tick ~ 5.4×10⁻⁴⁴ s (model assumption)"; description "1 tick ≈ 5.4×10⁻⁴⁴ s is a model assumption" | "1 tick ≈ 0.571 t_P ≈ 3.1×10⁻⁴⁴ s (model assumption)", or drop the number (it depends on the declared Wilson angle φ = 1.4) | 3.4, 6.1 |
| E14 Sec. 3.3 | same, scene 1 and description | same | 3.4, 6.1 |
| E15 Sec. 3.5 | same, scene 3 and description | same | 3.4, 6.1 |
| E16 Sec. 6.9 | same, scene 1 (YouTube description has no tick number) | same | 3.4, 6.1 |

Claims in these four match the paper (Sec. 3.3, 3.5, 6.9 and Bell CHSH 2.822 ± 0.007 are unchanged). Optional: E10 can add the four-component result (CHSH 2.8284271; Sec. 5.5, S7); E16 can add the new paragraph that repeated measurement suppresses tunnelling (Sec. 6.9, Zeno). Naming (O): on-screen `decohere(angle)` for the read; the paper's pointer API calls it `read(a, i, basis, setting)` (Sec. 5.5) and uses `decohere()` for the commit.

## Videos kept as they are (checked)

| Video | What I checked | Optional |
|---|---|---|
| E9 Delayed choice | Sec. 4 unchanged since 3 Nov; screen text matches (D0 smooth; D1/D2 sub-fringes; sums back) | none |
| E11 Bell inequality | 25% vs 33%, cos²(120°) = 0.25, `entangle()` then read; consistent with Sec. 5.5 (entanglement only by explicit call) | rename `decohere(angle)` to `read` |
| E12 Double slit | On-screen: fringe spacing 358 sites vs λL/d = 383 (visibility 0.92); first visibility zero at source-gap d = 115 (0.03). Toy numbers, labelled as such; consistent with the paper's coherence check (Sec. 7.8 / double-slit toy) | none |
| E13 Three slit / polarizers | Standard optics, no paper section. Note Sec. 8.1: the paper's three-slit I₃ ≈ 0 came "from summing squared amplitudes ... on an older rule, not from a read of the interface"; the video does not claim otherwise | none |
| E4 Expansion | Matches Sec. 6.19 ("Busy nodes do not expand"; "mechanism open") | none |
| E5 Higgs ripple | Matches Sec. 6.10 (unchanged) | could mention "mass as a fixed rate card" |
| E17 Three bodies | Not in the paper (separate toy). "12 cells per unit" are simulation grid cells, not BCC nodes | say "grid cells" to avoid confusion |
| E18 OP2 collapse v3 | Separate toy, not in paper v2; already carries "toy model, not measured collapse dynamics" | none |
| E19 Lensing v2 | "local c unchanged", "equivalence not demonstrated", "not a calculated prediction": consistent with Sec. 6.12 | none |

# 5. Published toy-model suite (separate series; scope for you to decide)

Playlist PLIGgzqwX__Dc "BCC toy-model simulation suite (bcc_test4)", 14 videos, all public. These are toy simulations from the `spacetime/` code (module videos), not explainers of the paper, so I propose **out of scope** unless you say otherwise.

| # | Video | id | Notes |
|---|---|---|---|
| 1 | Baryon masses from a 3-parameter pair-spin model | nbOVSJi7yLI | |
| 2 | Quark loops, gluon loops and lattice pile-up | bKtoMvrpJAE | |
| 3 | Meson spectrum and flux-tube string breaking | fFVG9u06dxU | |
| 4 | Gauss's law and a double slit on a lattice | bhFEajpNxGU | |
| 5 | A two-channel Pascal walk and dark nodes | 33KM4VuuyAo | |
| 6 | Congestion, ray lag and aimed wave packets in 3D | Ct3I7biau6Q | |
| 7 | Network-deadlock horizon in a 3D lattice | sETLNTBxxIc | |
| 8 | Λ⁰ (uds): bare quarks to gluon-dressed mass | kLZ56YGMFB0 | |
| 9 | Dark-matter halo solver | n45-gdA_MU4 | |
| 10 | Weak-field GR on the lattice | OPWMmmk8ePs | |
| 11 | Virtual force carriers on the lattice | Cc8rLK_76_o | description: "6-face lattice, one hop per tick" (toy lattice, not the paper's BCC rule) |
| 12 | Kugelblitz core spin and star recoil (toy model) | PgoVJmm26rQ | |
| 13 | Relativistic Mercury from 0 K Up (Toy Model) | 1a22W891nPI | Description already says thresholds (4.15, 234.32, 629.88 K) are measured values typed in, "not predictions" (matches `68964a6`). Repo: `video/spacetime/relativistic_mercury/` |
| 14 | How a BCC Node Becomes a Truncated Octahedron | aHp-AUD34Ek | Voronoi video (0.770 V_P, HOP = ℓ_P); no paper conflict |

# 6. What waits on spacetime's three open items

I could not find the labels "b1" or "two loose pngs" in the repository, so these are my readings; please confirm.

| Open item | My reading | Waits | Can go ahead now |
|---|---|---|---|
| **Closed form for b1** | The coefficient b in Sec. 6.2: Δc/c = b·mc²/E_P for a massive walker (now numerical: −0.049 at φ₀ = 1.4; −2.0×10⁻²⁴ electron). The paper already has the closed form for c₀(φ) = ½√(1+3 sin²φ). | In the long explainer: any number for the massive-walker speed shift, any slide that states the shared mixing budget's consequence, and the Sec. 6.1 "maximum Lorentz factor" statements (γ_max about 2.4×10²² for an electron). | The massless light-speed wording (Sec. 6.1) and the 1D toy. |
| **Two loose pngs** | Unknown. Paper figure PNGs are not in the repo (they exist only inside the PDF), so these could be paper figures. | Figure slides in E1 and E2 (CHSH, paths, QCA, Binder, homing, solar, Mercury, kinks, node cap), if the loose pngs replace any of them. Fallback: extract from the 86-page PDF. | Everything that does not use a paper figure. |
| **S1** | Open: derive the energy-share (Born) read. | Nothing is blocked. Rule for all videos: keep "postulate; energy-share read assumed; agreement holds by construction". Do not say "derived". If S1 changes, E2 ch. 4 and ch. 12 and E1's "Honest Status" slide need a second look. | Chapters 4 and 5 wording above. |
| **C5(a) closed** | Sec. 5.5 line 359: "An N-outcome energy-share read has the same odds as any tree of two-outcome energy-share reads ... adds nothing to the substrate". The paper does not use the label C5(a). | Recommend **not** adding it to any video (stripped down; it is an algebraic consistency note). Your call (question 5). | n/a |

Also worth a second look before final render: spacetime's edits may land again, so I will diff the paper against `5be794ae` before each render.

# 7. Proposed order of work

1. **Your review of this plan** (nothing else starts before it).
2. **Claims ledger.** One short document of the exact new sentences per video (from section 4), checked against `5be794ae`; a PDF for your sign-off.
3. **Quick patches** (low risk, short): E10, E14, E15, E16 tick label; E7 and E8 wording; E6 distant-observer wording; E3 visual check. Review stills and final cut before delivery.
4. **Short explainer** E1: only if you want the optional BCC visuals or figure refresh.
5. **Long explainer** E2 (largest): revised script and `.srt`; re-voice changed cues; re-render affected chapters; replace the information-cap chapter. Chapters holding b-dependent numbers go last, after spacetime closes b1.
6. **YouTube metadata** fixes (descriptions only) and any re-uploads, **only after your approval**. Nothing is pushed to the repo without your word.

# 8. Open questions for Edmond

1. **Scope.** Redo the 17 section/explainer videos above and leave the 14-video toy-model suite and the two Manim clips alone?
2. **Long explainer.** Correct it as is (about 37 min), or also shorten it, since your preference is stripped down? Re-voice only the changed cues, or the whole narration for consistent pacing?
3. **Which long and illustration videos are public?** The long explainer, Higgs, expansion and light-slowing are not visible on the channel (private or unlisted?). Should they be published after the redo, or stay as repo files?
4. **How to publish fixes.** For tick-label fixes: new upload and delete the old, replace via a new version, or fix descriptions only and leave the video? (Description edits do not need a re-render.)
5. **Mentions.** Should the long explainer mention (a) the shared mixing budget, (b) the N-outcome read result (C5(a))? My recommendation: (a) one qualitative sentence only after b is closed, (b) no.
6. **Tick label.** Show "1 tick ≈ 0.571 t_P ≈ 3.1×10⁻⁴⁴ s" or remove the number from the videos? It depends on φ₀ = 1.4, which the paper calls a declared choice.
7. **Visuals.** Redraw the opening scenes (E1) and the light-bend toy (E8) with the BCC grid, or keep square grids labelled "schematic"?
8. **Wording on the channel (outside the paper).** The description of MAsve6q_Yg8 says "zero-knob first-principles derivations ... predicting eta = 5.90e-10" while the paper keeps matter-antimatter asymmetry open (Sec. 3.6, S4). Do you want that description softened, given your rule of never calling hand-set values "predicted"?
9. **The two loose pngs and "b1".** Confirm my readings in section 6.

# Appendix A. Method notes and sources

* Paper changes since each video: `git log` on `space-ledger-v2.md` (49 commits since 29 Oct). Relevant commits: `5a00f03` (13 Nov, light-cost lines labelled distant-observer delay), `c3acbef` (5 Nov, Bekenstein-Hawking targets dropped), `0f71587` (4 Nov, causal-network fallback removed), `66ee62f` (one BCC orbit), `14f4612` (28 Nov, tick τ = c₀/√3 ≈ 0.571 t_P and direction-dependent hop limit), `b999627` and `803fb27` (28 Nov, per-BCC-node bookkeeping: K_max 1421/ℓ_P⁴, R_min ×0.9165, minimum horizon mass 0.15 m_P), `9d880e2` (28 Nov, shared mixing budget), `53ce01a` (28 Nov, N-outcome read note).
* Section renumbering since the long explainer was made: old 6.14 → 6.12; 6.18 → 6.13; 6.15 → 6.4; 6.16 → 6.17; 6.17 → 6.18; 6.12 (Higgs) → 6.10; 6.13 (info cap) → 6.5. Figure renumbering: old Fig. 12 → 15, 13 → 16, 15 → 18, 17 → 20, 19 → 13, 20 → 21 (Figs. 4, 6, 7 unchanged).
* On-screen text was read by OCR, so a few phrases may be garbled; numbers quoted above were cross-checked against scripts, descriptions or the paper.
* Files: `/workspace/ledger_redo/` holds the clone (`repo/`), OCR text (`ocr/`), YouTube metadata (`yt/`, `yt_all.txt`, `yt_meta.json`) and thumbnails (`thumbs/`).
