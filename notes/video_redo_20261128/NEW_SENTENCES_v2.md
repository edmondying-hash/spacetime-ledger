---
title: "Space-Ledger video redo: exact new sentences (v2)"
subtitle: "For Edmond's review. Nothing rendered, uploaded, published or pushed."
---

**Prepared 2026-11-28 (ET), v2.** This revises `NEW_SENTENCES.pdf` (v1, sha256 `f79c4a29…5e70`) after your reply of 9:36 PM ET. The v1 files are unchanged.

# Changelog versus v1

Your twelve answers, applied in full:

1. **All 19 videos stay in scope** (15 public explainers plus the four unpublished repo files). The toy-model suite and Manim clips stay out of scope, except the one YouTube title-and-description edit on MAsve6q_Yg8 that you asked for.
2. **Budget sentence only.** Cue 100a stays. Cue 100b and its on-screen caption are removed. The closed form of b stays in the paper (Sec. 6.2) and is not in any video.
3. **E6 neutron-star label.** No 0.65c, no footnote. The label is now "slower than c to a distant observer".
4. **E3** is description-only for now; whether a re-render is needed is decided at the render check.
5. **E7 left as is on screen:** no re-render, and the optional "each costing more to cross" phrase is not added to the picture. The description-only edit from v1 still stands, because the current YouTube text says the signal "slowing" and "speeding up", which the paper does not (Sec. 6.12). That is a wording change only, which matches your earlier rule of description-only edits where only the wording changes.
6. **M1 title softened on YouTube only.** The `spacetime` repo is not touched.
7. **Audio.** Re-voice changed cues only. If the narration is one file and cannot be split, regenerate the unchanged text too, with no change to that text.
8. **Both optional trims taken:** cues 387–390 and 439–444 are cut. The runtime estimate is now about 32:56 (v1 was about 34:06).
9. **Hz numbers stay dropped** (cues 419–424).
10. **Figure mapping by caption is confirmed** (Figs. 12 and 13 for the rest-frame toys, and the other relabels in section 3.2).
11. **E1 redraw is limited to the grid scenes** (0:24 to 0:56). The double-slit opening is not redrawn.
12. **E8 is a re-skin only.** The weak-bend retest bars stay, labelled schematic. The numbers are not re-run on the BCC grid.

The twelve open questions from v1 are closed. Any remaining items are in section 6.

# 0. Source of truth and what I applied

* **Paper:** `edmondying-hash/spacetime-ledger` at `d30595ff` (`5be794ae` plus "Sec. 6.2: closed form of the speed shift under the shared mixing budget"). I diffed the two: the only change is one new bullet in Sec. 6.2 ("Closed form of the speed shift (derived)", 7 lines in `space-ledger-v2.md`, and the PDF rebuilt). Nothing else moved, so every citation in the plan still holds. The PDF is 86 pages.
* **b closed form (Sec. 6.2, d30595ff):** with the shared budget, Δc/c = b·mc²/E_P with b = −sin 2φ₀ / (2√3 √(1 + 3 sin²φ₀)). At φ₀ = 1.4 that is b = −0.049 (I recomputed it: −0.0489). Without the budget it is +0.0244, so the budget gives −2 times that value. For an electron Δc/c ≈ −2.0×10⁻²⁴. The paper labels it a toy, symbol-evaluation result (Hypothesis, toy-tested; "derived" for the closed form). Per your answer, this number and formula do not appear in any video.
* **The two loose pngs:** `dirac4.png` (paper page 31, Fig. 10) and `node_cap.png` (page 66, Fig. 21). I extracted both from the `d30595ff` PDF and they are pixel-identical to the files in `/workspace/paper_dirac4_cellvol_draft_20261128/` and `/workspace/paper_bhcap_pernode_draft_20261128/`. The stale `/workspace/whitepaper/` copies were not used. Only `node_cap.png` appears in a video (the long explainer, chapter 10). `dirac4.png` is in none of them.
* **S1 stays open:** the Born rule is worded as a postulate exactly as in Sec. 3.3 and S1/S7 (sample, lock, continue; energy-share read assumed; agreement "holds by construction").

**Your eight answers from 9:17 PM ET, as applied, plus the twelve above:**

| # | Your answer | What it does here |
|---|---|---|
| 1 | Scope: explainers in, toy suite and Manim clips left alone | All 19 explainer items are covered, plus the YouTube title-and-description edit on MAsve6q_Yg8 |
| 2 | Correct and trim the long explainer; re-voice changed cues only | Section 3: 32 re-voiced edit blocks, 3 inserted cues, 10 cut ranges, estimated 37:08 → about 32:56 (updated after the two extra trims and the drop of cue 100b; exact figure in 3.3) |
| 3 | The four unpublished stay repo files | E2, E4, E5, E6: repo files only, no upload |
| 4 | Re-renders as new uploads, old ones unlisted; description-only where only wording changes | Each video below is tagged `NEW UPLOAD`, `DESCRIPTION ONLY`, `REPO FILE ONLY` or `KEEP` |
| 5 | One plain sentence on the shared budget; no C5(a) | Cue 100a (block C-08) only. Cue 100b is gone. C5(a) appears nowhere |
| 6 | Drop the tick number | Section 2.1: every on-screen and description occurrence, and the cue-level numbers in the long explainer. Hz numbers stay dropped |
| 7 | Redraw opening and light-bend on BCC | Section 2.4: E1 grid scenes only; E8 re-skin only, bars labelled schematic |
| 8 | Soften the eta description | Section 5: MAsve6q_Yg8 description, and a softened YouTube title. The `spacetime` repo is not touched |

# 1. Actions at a glance

| ID | Video | YouTube id | Action |
|---|---|---|---|
| E1 | The Quantized Space-Ledger, Explained (short, 3:25) | LS9CcIY-Vsk | `NEW UPLOAD` (BCC redraw of grid scenes only, two re-voiced lines), old one unlisted; new description |
| E2 | Long explainer v3 (37:09) → v4 | none | `REPO FILE ONLY`: corrected and trimmed, about 32:56 |
| E3 | How a Photon Moves Through a Lattice of Space | k8QtwZfWCCk | `DESCRIPTION ONLY` now; whether a re-render is needed is decided at the render check |
| E4 | Expansion between galaxies | none | `REPO FILE ONLY`, `KEEP` (no change) |
| E5 | Higgs ripple | none | `REPO FILE ONLY`, `KEEP` (no change) |
| E6 | Light slowing, three panes | none | `REPO FILE ONLY`: on-screen label fix, re-render in the repo |
| E7 | Cassini Radio Signal Delay | G36dtMsh5UU | `DESCRIPTION ONLY` (on-screen left as is; no re-render) |
| E8 | Light bends from node congestion | M6qappv3EcA | `NEW UPLOAD` (BCC re-skin, one added line, bars labelled schematic), old one unlisted; new description |
| E9 | Delayed-Choice Quantum Eraser | guVQa4xxM2w | `KEEP` |
| E10 | Bell's Theorem: Two Photons, One Record | 1EXK3BNI3bY | `NEW UPLOAD` (tick label removed); new description |
| E11 | Bell Inequality: 25% vs the 33% Local Limit | H57lLI5HtVM | `KEEP` |
| E12 | Double Slit, One Photon at a Time | qfZbLgipod4 | `KEEP` |
| E13 | Three Slits, Three Polarizers | 543r7gsiN1g | `KEEP` |
| E14 | Why Light Arrives as a Click (Sec. 3.3) | YXex2b4MpVY | `NEW UPLOAD` (tick label removed); new description |
| E15 | The Arrow of Time as a Growing Record (Sec. 3.5) | iqiyiKiIFr8 | `NEW UPLOAD` (tick label removed); new description |
| E16 | Quantum Tunneling: One Click in Two Million (Sec. 6.9) | HjxBsqA6s5w | `NEW UPLOAD` (tick label removed); description unchanged |
| E17 | Three Bodies on the Ledger Grid | -N9L15waELo | `KEEP` |
| E18 | Inward collapse in a toy model (revised) | HE-1zhp30KA | `KEEP` |
| E19 | Light bending: GR geometry vs BCC congestion idea | BF5XGh0hO3w | `KEEP` |
| M1 | 3D BCC Spacetime Lattice (Manim) | MAsve6q_Yg8 | `DESCRIPTION AND TITLE ONLY` (softened, section 5). The `spacetime` repo is not touched |

New uploads: E1, E8, E10, E14, E15, E16 (6). Description-only (or title-and-description) edits: E3, E7, M1 (3). Repo-file-only: E2, E6 (re-render in the repo), E4, E5 (no change). Keep: E9, E11, E12, E13, E17, E18, E19.

# 2. Cross-cutting changes

## 2.1 Tick-number removals (complete list)

The old tick label is "1 tick ≈ 5.4×10⁻⁴⁴ s (model assumption)", which is one Planck time. The paper's tick is τ ≈ 0.571 t_P ≈ 3.1×10⁻⁴⁴ s (Sec. 3.4, 6.1), which depends on the declared Wilson angle φ₀ = 1.4. Per your answer, no tick number appears anywhere. The tick counter in the photon video ("tick = 70") is a frame count, not a duration, and stays. The frequency-ceiling Hz numbers in the long explainer stay dropped, as in v1.

| Where | Old | New |
|---|---|---|
| E10 on-screen, scene 1 (0 s) and scene 5 (36 s) | "1 tick ~ 5.4×10-44 s (model assumption)" | label deleted; the footer "Illustration of a proposed model" stays |
| E14 on-screen, scene 1 (0 s) | same | label deleted |
| E15 on-screen, scene 3 (12 to 14 s) | "1 tick ~ 5.4x10-44 s (model assumption)" | label deleted; the caption "Old blocks never move; new ones go on top" stays |
| E16 on-screen, scene 1 (0 s) | same | label deleted |
| E10, E14, E15 YouTube descriptions | "Animation timing is exaggerated; 1 tick ≈ 5.4×10⁻⁴⁴ s is a model assumption." | "Animation timing is exaggerated." |
| E2 cues 187–190 | "each node performs at most one update per Planck time, about ten to the forty-three per second" | "each node performs at most one update per tick" (section 3, C-17) |
| E2 cues 419–424 | clock rate 1.85×10⁴³ Hz and ceiling 9×10⁴² Hz | numbers dropped (section 3, C-41); the frequency ceiling is stated as "of order the Planck energy, about five and a half times the Planck energy" |

## 2.2 Shared mixing budget: one plain sentence

Where: long explainer, mass chapter, new cue **100a** (block C-08), right after cue 100 (7:20). Nowhere else. There is no second sentence and no on-screen caption for b.

> "In the paper's four-component version, the mass mixing and the Wilson layer, which removes spurious lattice copies of the particle, draw on one fixed budget per cycle, so giving a walker mass leaves less of that budget for the Wilson layer." (Sec. 6.2, shared mixing budget)

## 2.3 The b closed form: dropped from the videos

Per your 9:36 PM ET answer, cue 100b and its on-screen caption are not in this version. The closed form stays in the paper (Sec. 6.2, "Closed form of the speed shift (derived)"). Nothing in the short explainer or the illustration videos carries a mass-speed claim, so b appears in no video.

## 2.4 BCC redraw notes (E1 grid scenes and E8 re-skin)

The paper's grid is one BCC orbit of the integer cubic grid: sites whose three coordinates are all even or all odd, each joined to its 8 corner neighbours (±1, ±1, ±1). There are **no axis links** (the axis neighbours at distance 2 are not linked). Both current drawings are flat square arrangements: E1 shows a rectangle of squares joined by axis lines plus diagonals (a 2D diagram of 5 rows × 13 columns); E8 shows a square grid with a circular "mass" blob and the caption "Squares stay square."

* **E1, grid scenes only (0:24 to 0:56, "The Spacetime-Ledger", "Client and Server", "No Infinities").** Redraw as a shallow 3D BCC slab in perspective, two interleaved node colours (corner sites and body-centre sites) and the 8 diagonal links per node, no axis links. The "client" layer sits over the server slab as now. Keep the bright/dim pulse animation, the dark style and the channel X watermark. Caption on the first grid scene: "Schematic: body-centred cubic grid, 8 links per node (Sec. 1.2)." The double-slit opening scenes (0:00 to 0:24) are not redrawn.
* **E8 (all scenes): re-skin only.** Redraw the same square-grid animation on the BCC lattice, without re-running the weak-bend numbers. The mass is a ball of nodes, coloured quiet → busy → jam. The ray is a path of node-to-node hops through the slab, leaning toward the busy region. Replace the caption "A busy lump: cool quiet → hot busy. Squares stay square." with "A busy lump: cool quiet → hot busy. Nodes stay fixed on the grid." Replace the closing text "nodes stay square : workload = congestion" with "nodes stay fixed: workload = congestion". Keep "Rigid grid. Congestion, not bent geometry." and the tally bars "(weak-bend retest v2)". Label those bars **schematic**: they come from a square-grid toy and are not re-run on BCC.
* **E8 added line (scene "Ticks slow near the jam", 32 s)**, after "Ticks slow near the jam. The path leans toward the hot region." add the caption: "Slower ticks alone give about half the bend. An equal extra routing cost per link gives the full value (toy model; open problem 7)." (Sec. 6.12.)

# 3. E2: long explainer v3 → v4 (cue-by-cue)

Cue numbers are those of `space_ledger_long_v3.srt` (453 cues, 37:09). Times are the cue start times. Each block is **EDIT** (the old cues are replaced and **re-voiced**), **INSERT** (a new cue, re-voiced) or **CUT**. Every cue not named in a block is kept unchanged. Re-voice only the cues marked EDIT or INSERT, and keep the existing audio on every unchanged cue, if the narration can be cut at cue boundaries. If the narration is one file and cannot be split, regenerate the whole track from the new script, including the unchanged text (that text itself does not change). The kept ranges are listed in 3.3. "Old" is the exact old cue text, joined. Section numbers are from `d30595ff`.

## 3.1 Changes, in order
**C-01. EDIT cues 3 (0:10), re-voiced · Sec. title page** (Intro)

* Old: "This video follows the current, revised seventy-three page version of the paper."
* New: "This video follows the current, revised eighty-six page version of the paper."
* Why: Page count (README at 5be794a says 86 pages).

**C-02. EDIT cues 30 (2:06), re-voiced · Sec. 1.1** (Ch. 1)

* Old: "and it operates at a scale approaching zero length, the Planck regime."
* New: "and it operates below the Planck length: it has no position or size that a client can resolve, and distance is defined only between nodes."
* Why: Server layer wording changed 1 Nov (e62db04).

**C-03. EDIT cues 36–43 (2:32), re-voiced · Sec. 1.2** (Ch. 1)

* Old: "Why assume discrete nodes at all? The paper cites three lines of standard physics that hint in that direction. First, black-hole entropy: the Bekenstein-Hawking result, S equals k A over four l P squared, read as a bound, caps the information in a region by its boundary area. Second, ultraviolet divergences in quantum field theory, which a physical minimum length would cut off naturally. Third, an operational limit: probing below roughly the Planck length would take so much energy in so small a region that it would form a black hole."
* New: "Why assume discrete nodes at all? The paper gives two hints from standard physics. First, ultraviolet divergences in quantum field theory, which a physical minimum length would cut off naturally. Second, an operational limit: probing below roughly the Planck length would take so much energy in so small a region that it would form a black hole."
* Why: Sec. 1.2 now lists two lines, not three. The Bekenstein-Hawking line was dropped on 5 Nov (c3acbef). Also remove the on-screen entropy formula S = kA/4 l_P squared.

**C-04. EDIT cues 57 (4:03), re-voiced · Sec. 6.1 (Fig. 6 caption)** (Ch. 1)

* Old: "energy, squared. On this cubic test grid, the hop-path front becomes round:"
* New: "energy, squared. On a simple cubic test grid, not the model's body-centred grid, the hop-path front becomes round:"
* Why: Fig. 6 is a simple-cubic illustration; the BCC case is not shown.

**C-05. EDIT cues 59 (4:12), re-voiced · Sec. 1.2, 7.3 (removed 4 Nov, 0f71587)** (Ch. 1)

* Old: "A random, causal-set-like network is kept as a fallback if boost invariance requires it."
* New: "The paper excludes a random, causal-set-like network, because it would break the fixed link spacing and the symmetry of the links."
* Why: Fallback removed.

**C-06. EDIT cues 63–64 (4:32), re-voiced · Sec. 1.1, 6.1** (Ch. 1)

* Old: "That gives a client-side speed limit of c equals a over tau, which matches the Planck length over the Planck time by construction."
* New: "That hop limit depends on direction, and clients cannot see it. The light speed the update rule actually realises is c, inside that limit. It matches the Planck length over the Planck time because the Planck units are defined from c."
* Why: Your fix 1 (light-speed wording). On-screen slide: replace "c = a/tau = l_Pl/t_Pl" with "c realised inside a direction-dependent hop limit of one node per tick (about 1.01c along axes, about 1.75c along corner links; simulation result, Sec. 6.1)".

**C-07. EDIT cues 98–100 (7:09), re-voiced · Sec. 6.1, 6.2** (Ch. 3)

* Old: "This follows Feynman's checkerboard model and the Dirac quantum walks and quantum cellular automata in the literature. A massless excitation hops one node per tick and travels at exactly c. A massive one zigzags, so each hop is still at c, but the average drift is slower."
* New: "This follows Feynman's checkerboard model and the Dirac quantum walks and quantum cellular automata in the literature. A massless excitation travels at the realised light speed c, inside a direction-dependent hop limit of one node per tick. A massive one zigzags, so its average drift is slower."
* Why: Your fix 1; drops the one-node-per-tick = c wording and the 'each hop is still at c' clause, which holds only in the 1D toy.

**C-08. INSERT after cue 100 (7:20) · Sec. 6.2 (shared mixing budget)** (Ch. 3)

* New: "In the paper's four-component version, the mass mixing and the Wilson layer, which removes spurious lattice copies of the particle, draw on one fixed budget per cycle, so giving a walker mass leaves less of that budget for the Wilson layer."
* Why: The one plain sentence on the shared budget that you asked for. No formula in the narration.

**C-09. CUT cues 111–114 (8:28 to 8:49) · Sec. 6.2** (Ch. 3)

* Old: "In a one-dimensional run of 300 ticks, probability outside the light cone was exactly zero, packet speeds matched the dispersion formula to within 0.013, and probability was conserved to about ten to the minus thirteen. Naive in-place updates, by contrast, wipe data, leak probability, or break the light cone."
* New: none (cut). 1D run statistics (300 ticks, 0.013, 1e-13). Detail stays in the paper.

**C-10. EDIT cues 118–120 (8:51), re-voiced · Sec. 6.1, 6.15, 7.8** (Ch. 3)

* Old: "the excitation is at rest. Special relativity then emerges at low energies, but is not built in exactly; deviations would appear at order E over the Planck energy or higher, depending on the graph."
* New: "the excitation is at rest. Special relativity then emerges at low energies, but is not built in exactly: on the body-centred grid the leading departure is quadratic, of order E over the Planck energy, squared."
* Why: The old 'order E over the Planck energy or higher' hints at a linear term, which the paper excludes.

**C-11. CUT cues 128–139 (9:35 to 10:32)** (Ch. 3)

* Old: "Neutrinos show frequency structure directly. Each flavor state is a superposition of three mass states, mixed by the PMNS matrix. The phases of the mass components advance at rates that differ in proportion to the mass-squared differences, so the flavor composition oscillates with distance L and energy E, with phase proportional to delta m squared L over four E. This was established by Super-Kamiokande and SNO, and recognized by the 2015 Nobel Prize. The curve on screen is an illustrative two-flavor sketch, not fitted data. Everything about neutrino oscillation just described is standard physics. The harmonic picture reinterprets it and does not derive it. The model does not currently predict the mass-squared splittings, the mixing angles, or the absolute neutrino mass scale, and it would gain real support only if those quantities followed from the network's mode structure."
* New: none (cut). Neutrino-oscillation detail (standard physics, not a ledger result). The generations cues 121-127 stay.

**C-12. EDIT cues 151–162 (11:24), re-voiced · Sec. 3.3 (Read-out postulate), 8.1 (S1, S7)** (Ch. 4)

* Old: "Decoherence explains why alternatives stop interfering, but not why one definite outcome occurs. The read-out postulate states: when a client-side system extracts information from the ledger, creating an irreversible, decohered record, exactly one outcome k is sampled, locked, and returned to the client side, with probability equal to the squared magnitude of c k. That is, the Born rule is taken as the ledger's read-out rule. The paper stresses that this is a postulate, not a derivation, and calls deriving it the main open problem. The revised version narrows that problem. Gleason's theorem shows that, given a Hilbert-space structure and additive outcomes, the square is the only consistent read-out. The remaining question is why server-side amplitudes behave like rotatable arrows, that is, why the ledger's state space carries a complex Hilbert-space structure with unitary evolution. It is also open whether the read-out is a physical server-side update or only a client-relative fact."
* New: "Decoherence explains why alternatives stop interfering, but not why one definite outcome occurs. The read-out postulate states that when a client creates an irreversible, decohered record, it performs one read. First, sample: draw one outcome k with weight equal to the squared magnitude of c k. Second, lock: the client keeps k in its own record, so later reads by that client, or by any client correlated with it, return the same value. Third, continue: later reads are conditioned on k. The lock is client-side bookkeeping, not a change to the server's update rule. The paper stresses that this is a postulate, not a derivation, and calls deriving it the main open problem, S1. In the toy tests the read is by energy share, and with that read assumed the squared-amplitude odds follow by construction. What remains postulated is the read rule itself. Still open: why the ledger's amplitudes behave as complex arrows with unitary updates, and how the server stores entangled states."
* Why: Born rule stays a postulate, worded as in the paper. Replaces 'Gleason narrows the problem' (cues 157-162), which is no longer how S1 is stated.

**C-13. EDIT cues 163–170 (12:27), re-voiced · Sec. 3.3, Figs. 1-2** (Ch. 4)

* Old: "The paper also tests alternatives numerically, with illustrative parameters: Sorkin's three-slit parameter kappa against measured bounds, merging detectors, and signalling through an entangled pair. Power rules give kappa of about five times ten to the minus three to four times ten to the minus two, exceeding both bounds. Softmax and exponential rules fail all three tests. Only the squared amplitude passes all three. This assumes additivity of the read-out, which a concrete ledger model would still have to justify."
* New: "The paper also tests alternative read-outs against three checks: Sorkin's three-slit parameter, merging detectors, and signalling through an entangled pair. The power, softmax and exponential rules each fail at least one check, and only the squared amplitude passes all three. This assumes an additive read-out, which a concrete ledger model would still have to justify."
* Why: Condensed from 8 cues; removes the numeric kappa range. Wording follows Sec. 3.3 (power rules exceed the bounds; |a|^3 passes one bound).

**C-14. CUT cues 176–180 (13:27 to 13:49) · Sec. 3.3** (Ch. 4)

* Old: "The paper uses an example from Abraham Pais. Einstein asked whether the Moon exists only when someone looks at it. The Moon is continuously scattered by sunlight, by cosmic microwave background photons, and by other particles. So in ledger terms it is queried continuously, and remains definite whether or not anyone observes it."
* New: none (cut). Pais/Moon example. Standard decoherence illustration, stays in the paper.

**C-15. EDIT cues 181–183 (13:49), re-voiced · Sec. 3.3 (Interpretive stance), 5.4** (Ch. 4)

* Old: "The caveat matters. Decoherence accounts for the suppression of observable superpositions, but it does not by itself select a single outcome, and the paper remains neutral among interpretations, such as Copenhagen and many-worlds, on how that selection is understood."
* New: "The caveat matters. Decoherence accounts for the suppression of observable superpositions, but it does not by itself select a single outcome. The paper takes a stance here: one global ledger that always evolves unitarily, with definite outcomes only in client records. That puts the model closest to a hidden-ledger reading, Bohm-like or relational, and not Copenhagen or many-worlds. The price is a preferred ordering of spacelike reads, which no client can observe."
* Why: Old text said the paper 'remains neutral among interpretations'; the paper now says it is not neutral.

**C-16. CUT cues 184–186 (14:05 to 14:21) · Sec. 3.3** (Ch. 4)

* Old: "A related example is the quantum Zeno effect, observed by Itano and colleagues in 1990: frequent queries keep re-committing the same state and suppress evolution. The paper calls this a reinterpretation that leaves the standard calculation unchanged."
* New: none (cut). Quantum Zeno aside. Stays in the paper.

**C-17. EDIT cues 187–190 (14:21), re-voiced · Sec. 3.3 (Query-rate limits)** (Ch. 4)

* Old: "The revision adds query-rate limits. Signals and records travel no faster than light. The Margolus–Levitin bound allows at most two E over pi h-bar orthogonal states per second. And, as a model assumption with no direct experimental support, each node performs at most one update per Planck time, about ten to the forty-three per second."
* New: "The paper also lists limits on how often a state can be queried. Signals and records travel no faster than light. The Margolus-Levitin bound allows at most two E over pi h-bar orthogonal states per second. And, as a model assumption with no direct experimental support, each node performs at most one update per tick."
* Why: Tick-number removal: the old 'one update per Planck time, about ten to the forty-three per second' is dropped (the paper has tau = 0.571 t_P, about 3e43 per second).

**C-18. INSERT after cue 195 (15:02) · Sec. 5.5 (Entanglement is made by an explicit call)** (Ch. 5)

* New: "Entanglement is made only by an explicit call to entangle, never by the update rule."
* Why: New paper statement (design rule).

**C-19. EDIT cues 196–197 (15:07), re-voiced · Sec. 5.5** (Ch. 5)

* Old: "A call, read, runs on the server: it computes the odds, locks the attribute for the whole set, and returns plus or minus one. No outcome is stored in advance;"
* New: "A call, read, runs on the server: it computes the odds and returns plus or minus one, and the client locks that value in its own record. No outcome is stored in advance;"
* Why: The lock is client-side in the paper's wording.

**C-20. EDIT cues 206–209 (16:03), re-voiced · Sec. 5.5, 8.1 (S1, S7)** (Ch. 5)

* Old: "The caveat is central. The read inserts the cosine-squared odds by hand, so this toy checks that the interface is consistent; it does not derive the Born rule. Deriving those odds from the node rules is listed as an open problem, as is how a grid of local cores carries out the joint read without client-detectable signalling."
* New: "The caveat is central. In this toy the read inserts the cosine-squared odds by hand, so it checks that the interface is consistent and does not derive the Born rule. A second test on the four-component node reproduces the same odds with no cosine-squared coded, but only with the energy-share read assumed, so the agreement holds by construction. Deriving that read is open problem S1."
* Why: S7 wording from the paper.

**C-21. EDIT cues 216–238 (16:53), re-voiced · Sec. 6.5 (c3acbef)** (Ch. 6)

* Old: "Now the information cap. The Bekenstein-Hawking entropy of a black hole is A over four l P squared, in natural units. Converted to bits, that is about one bit per four ln two, roughly 2.77 Planck areas, or about 0.36 bits per Planck area. Under the holographic principle, no region can hold more information than a black hole of the same boundary area. The paper applies this to cubic Planck nodes carrying one qubit each. A single cube has six faces of one Planck area, so its cap is about 2.2 bits, and one qubit fits. But for a block N nodes on a side, independent qubits would give N cubed bits, while the surface cap is only about 2.2 N squared. The volume count exceeds the cap once N is larger than about 2.2. So inside a block N nodes wide, each node can carry at most about 2.2 over N independent bits: about 0.2 for N equals ten, and about ten to the minus twenty for a proton-sized region, where N is around ten to the twenty. The interpretation is that each node can still hold a qubit, but node states within a region cannot all be independent. Nearly all must be entangled with one another or determined by the boundary, so free degrees of freedom scale with surface area rather than volume. In ledger terms, the server stores a region largely through its boundary, with a tightly correlated interior. This is consistent with holography and with proposals, by Van Raamsdonk and by Maldacena and Susskind, that spacetime connectivity arises from entanglement. The caveats: the argument assumes the holographic bound applies to the lattice, which has not been proven for a discrete network. A simple cubic lattice is anisotropic, so the factor 2.2 depends on node shape, although the N squared versus N cubed scaling does not. And the model does not yet supply an update rule that produces area-law entanglement."
* New: "Now the information cap. The paper no longer treats the Bekenstein-Hawking black-hole bound as a target. It records two finite-capacity statements instead, both offered as candidate constraints and not as derived results. First, a finite processing rate: the Margolus-Levitin theorem limits how fast a system of a given energy can change state, so each node has a finite clock rate set by its load. Second, a toy on the eight-cable body-centred grid: the classical information a region shares with the rest of the grid follows the number of cables crossing its boundary, not its volume. A straight-line fit against cable count has R squared of 0.999, against 0.93 for node count, at one bit per tick per cable. The caveats: this is classical mutual information, the signal-to-noise choice of one is a choice, the grids are small, and the nonlinear case is unconfirmed. Cell geometry also changes how many cables cross a surface, so a figure from one lattice does not transfer unchanged to another."
* Why: Replaces the old Bekenstein-Hawking chapter body (2.2 bits per cubic node, 0.36 bits per Planck area, 2.2 over N). Cues 211-215 (network tensor) and 239 onward stay. On-screen: delete the BH-bound slides; show a two-line text card and a cable-count versus volume sketch (no new numbers beyond those in the narration).

**C-22. CUT cues 256–262 (20:20 to 20:59) · Sec. 6.10** (Ch. 7)

* Old: "There is published precedent for near-criticality. Froggatt and Nielsen in 1996 proposed two degenerate minima of the effective potential, one near the Planck scale, and predicted a top mass of 173 plus or minus 5 GeV and a Higgs mass of 135 plus or minus 9 GeV. Shaposhnikov and Wetterich in 2010 argued that asymptotically safe gravity drives lambda toward zero near the Planck scale, giving about 126 GeV. Buttazzo and colleagues in 2013 showed the measured parameters place the vacuum close to the stability boundary."
* New: none (cut). Froggatt-Nielsen, Shaposhnikov-Wetterich and Buttazzo precedents. Detail stays in the paper.

**C-23. EDIT cues 263–264 (20:59), re-voiced · Sec. 6.10** (Ch. 7)

* Old: "The paper reports an independent rerun using two-loop Standard Model running with Buttazzo matching conditions. Imposing lambda at the Planck mass equals zero gives a Higgs mass"
* New: "The paper reports an independent rerun using two-loop Standard Model running with published matching conditions. Imposing lambda at the Planck mass equals zero gives a Higgs mass"
* Why: Cue 263 named 'Buttazzo matching conditions', whose introduction (cue 261) is cut.

**C-24. CUT cues 266–269 (21:18 to 21:44) · Sec. 6.10** (Ch. 7)

* Old: "Exact agreement would need a top mass near 171 GeV versus a measured 172.6, with roughly one GeV of interpretive uncertainty in the pole-mass translation. With current inputs, lambda reaches a minimum of about minus 0.011 between ten to the seventeen and ten to the nineteen GeV: the vacuum sits near a critical point and is metastable."
* New: none (cut). Top-mass and minimum-lambda detail. The rerun result (cues 263-265) stays.

**C-25. CUT cues 292–295 (23:33 to 23:50) · Sec. 6.10** (Ch. 8)

* Old: "Just past criticality, the measured vacuum value follows v squared proportional to kappa minus kappa c, as expected near a critical point. This figure shows the order parameter versus distance past the critical point, and the Monte Carlo estimates of m H over v."
* New: none (cut). Order-parameter and m_H/v figure cues. The Monte Carlo kappa_c values stay.

**C-26. EDIT cues 308–314 (24:53), re-voiced · Sec. 6.10** (Ch. 8)

* Old: "The caveats are substantial. The lattices are small and the error bars sizable. Gauge fields and the top quark are not included. A hypercubic lattice breaks rotational and Lorentz symmetry. Mean-field and Monte Carlo disagree on the direction of the shift, and the conversion from lattice units to GeV is schematic. For the homing rule, the residual bias of about 0.006 does not shrink from lattice size eight to twelve, the rule still has hand-set constants, and getting from ten to the minus three down to ten to the minus thirty-four is not addressed."
* New: "The caveats: the lattices are small, gauge fields and the top quark are not included, the hypercubic lattice breaks rotational symmetry, and the conversion to GeV is schematic. The homing rule still has hand-set constants, and getting from ten to the minus three down to ten to the minus thirty-four is not addressed."
* Why: Condensed from seven cues; same caveats.

**C-27. INSERT after cue 322 (26:00) · Sec. 6.12** (Ch. 9)

* New: "Here c over n is the speed a distant observer infers, a coordinate delay. Light measured locally still moves at c."
* Why: The paper states this sentence in 6.12; it is the distant-observer fix for the optical-metric picture.

**C-28. EDIT cues 324–325 (26:08), re-voiced · Sec. 6.12 (Planck-unit bookkeeping)** (Ch. 9)

* Old: "in Planck lengths. The Sun holds about 3.3 times ten to the 131 Planck-scale nodes, so its mean workload is about 2.7 times ten to the minus ninety-four Planck masses per node."
* New: "in Planck lengths. The Sun's volume is about 3.3 times ten to the 131 cubic Planck lengths, which holds about 4.3 times ten to the 131 nodes of the body-centred grid, so its mean workload is about 2.1 times ten to the minus ninety-four Planck masses per node."
* Why: Corner-hop BCC node volume 0.770 l_P cubed.

**C-29. EDIT cues 332–333 (26:49), re-voiced · Sec. 6.12 (The factor of two; OP 7)** (Ch. 9)

* Old: "The factor of two, equal time and space contributions, is still to be derived from an explicit node rule; that is open problem twenty."
* New: "Clock slowdown alone gives half of that value, 0.875 arc seconds. The full value needs an equal extra routing cost per link. A load-first link rule supplies that equal cost at toy level, but it is not yet derived from a full node rule; that is open problem seven."
* Why: Old text called the factor of two 'open problem twenty'. On-screen slide label: Fig. 18, Sec. 6.12.

**C-30. EDIT cues 334 (26:59), re-voiced · Sec. 6.12 (Mercury worked example)** (Ch. 9)

* Old: "Section 6.14 applies the same node-summed solar field to Mercury's orbit."
* New: "Section 6.12 applies the same node-summed solar field to Mercury's orbit."
* Why: Section renumbering.

**C-31. EDIT cues 340 (27:31), re-voiced · Sec. 6.13** (Ch. 9)

* Old: "Section 6.18 goes further, without a figure."
* New: "Section 6.13 goes further, without a figure."
* Why: Section renumbering.

**C-32. EDIT cues 343–344 (27:47), re-voiced · Sec. 6.13** (Ch. 9)

* Old: "beta equal to one. In simulation, the compounding relay gave 42.91 arc seconds per century, against about 43 observed. An additive relay gave 50.1, which the paper excludes."
* New: "beta equal to one. In simulation, the compounding relay gave 42.98 arc seconds per century, 42.91 from the orbit integration, against about 43 observed. An additive relay gave 50.1, which the paper excludes."
* Why: 42.98 is the paper's headline value; 42.91 is the orbit-integration value.

**C-33. EDIT cues 345–346 (27:59), re-voiced · Sec. 6.13, 6.12, OP 7** (Ch. 9)

* Old: "A strictly neighbour-relayed clock produced compounding without it being imposed, with beta reaching 0.9992 on the finest grid. Gamma equals one is still assumed, not derived."
* New: "A strictly neighbour-relayed clock produced compounding without it being imposed, with beta reaching 0.9992 on the finest grid. Gamma equals one is supplied only at toy level, by the load-first link rule; that is open problem seven."
* Why: Old text: 'Gamma equals one is still assumed, not derived'.

**C-34. EDIT cues 349 (28:23), re-voiced · Sec. 6.4 (Test 1)** (Ch. 9)

* Old: "Two toys test this. Waves on a cubic lattice slow by a direction-dependent amount of order"
* New: "Two toys test this. Waves on a simple cubic lattice slow by a direction-dependent amount of order"
* Why: Test 1 is on a simple cubic lattice, not the model's grid. On the BCC grid the speed difference between axis and body diagonal is (E/E_P)^2/18, axis fastest (6.1).

**C-35. EDIT cues 356–357 (29:03), re-voiced · Sec. 6.4 (Conclusion)** (Ch. 9)

* Old: "A proton spans about five times ten to the nineteen Planck lengths, so for accessible particles the effect is below about ten to the minus thirty."
* New: "A proton, with a charge radius of about 0.84 femtometres, spans of order ten to the twenty Planck lengths, so in this picture it is a very large pattern."
* Why: The paper no longer states the 10^-30 bound. On-screen slide for the rest-frame toys: Figs. 12 and 13 (the old 'Fig. 19').

**C-36. EDIT cues 368–379 (30:05), re-voiced · Sec. 6.18 (b999627, 803fb27)** (Ch. 10)

* Old: "Section 6.17 turns this into a rough numerical estimate, using a placeholder rule that no node carries more than about one Planck mass. A mass M then cannot be packed below a minimum radius, R min. General relativity's Kretschmann curvature grows as one over R to the sixth, without limit. With the cap it levels off at about 842 over the Planck length to the fourth, the same for every mass, because the saturated density is always about the Planck density. This figure shows the levelling-off for the Sun, one kilogram, and one Planck mass. The saturated radius is about 4.5 times ten to the minus twenty-three metres for the Sun, far inside its three-kilometre horizon. For the Sun as it is, the change from general relativity is around ten to the minus ninety-three, so the light-bending and Mercury examples are unchanged. In this toy, a horizon forms only above about 0.17 Planck masses, about four times ten to the minus nine kilograms."
* New: "Section 6.18 turns this into a rough numerical estimate, using a placeholder rule that no node carries more than about one Planck mass. A mass M then cannot be packed below a minimum radius, R min, counted in nodes of the body-centred grid. General relativity's Kretschmann curvature grows as one over R to the sixth, without limit. With the cap it levels off at about 1421 over the Planck length to the fourth, the same for every mass, because the saturated density is always about the Planck density. The paper's recommended form is a frame-independent limit on curvature, and this toy sets the numbers. This figure shows the levelling-off for the Sun, one kilogram, and one Planck mass. The saturated radius is about 4.1 times ten to the minus twenty-three metres for the Sun, far inside its three-kilometre horizon. For the Sun as it is, the change from general relativity is around four times ten to the minus ninety-four, so the light-bending and Mercury examples are unchanged. In this toy, a horizon forms only above about 0.15 Planck masses, about 3.3 times ten to the minus nine kilograms."
* Why: Counts per BCC node (0.770 l_P cubed). On-screen: Fig. 21 (old Fig. 20), image /workspace/paper_bhcap_pernode_draft_20261128/node_cap.png (sha256 ae23aad0...); slide label Sec. 6.18.

**C-37. CUT cues 387–390 (31:42 to 32:02) · Sec. 7.1** (Ch. 11)

* Old: "On a regular lattice, high-energy waves feel the grid, and a generic linear modification makes photon speed depend on energy. Two photons emitted together a distance D away, with energy difference delta E, would arrive separated by delta t of about xi times delta E over the Planck energy, times D over c."
* New: none (cut). Generic linear-dispersion formula (standard-physics setup for the Fermi and LHAASO bounds). The bounds themselves (cues 391-396) and the paper's quadratic response (cues 397-404) stay. Optional trim, taken.

**C-38. EDIT cues 397–404 (32:38), re-voiced · Sec. 6.1, 6.15, 7.1, 7.3, 7.8** (Ch. 11)

* Old: "The revised paper's response has two parts. First, the lattice rule it tested produces no linear term; its leading effect is quadratic. At Planck spacing, the fractional speed shortfall is one eighth of E over the Planck energy, squared, times a direction factor. For a 31 GeV photon, like the highest-energy photon from GRB 090510, that is about 8.1 times ten to the minus thirty-seven along an axis. Second, a random, causal-set-like network remains a fallback, under which first-order dispersion is expected to vanish."
* New: "The paper's response has two parts. First, the lattice rule it tested produces no linear term; its leading effect is quadratic. For the wave rule on the body-centred grid, the speed difference between the axis and body-diagonal directions is E over the Planck energy, squared, divided by eighteen, with axis signals fastest. For a 31 GeV photon, like the highest-energy photon from GRB 090510, that is about 3.6 times ten to the minus thirty-seven. Second, the paper excludes a random, causal-set-like network."
* Why: Old text used the simple-cubic coefficient (1/8; 8.1e-37) and kept the causal-set fallback. (E/E_P)^2/18 with E/E_P = 2.54e-18 gives 3.6e-37. On-screen slide label: Secs. 6.1, 6.15, 7.8.

**C-39. EDIT cues 405 (33:16), re-voiced · Sec. 7.4** (Ch. 11)

* Old: "The revision names an accessible test: gravity-mediated entanglement, as proposed by Bose"
* New: "The paper keeps one experiment as a consistency check: gravity-mediated entanglement, as proposed by Bose"
* Why: Section is now titled 'Consistency Check'. Cues 408-411 (expectation, null result, caveat) stay.

**C-40. CUT cues 412–418 (33:55 to 34:25) · Sec. 7.5** (Ch. 11)

* Old: "Relativistic effects of laboratory-scale sources have not been measured. The paper estimates fractional clock shifts: about 3.2 times ten to the minus twenty-four near a one-tonne tungsten block, and about four times ten to the minus twenty at the apex of the Great Pyramid from its own mass. Both lie below the roughly ten to the minus eighteen reached by today's best clocks. The node sum reproduces general relativity here, so such a test would check consistency, not separate the two."
* New: none (cut). Small-source clock shifts. Stays in the paper (7.5).

**C-41. EDIT cues 419–424 (34:25), re-voiced · Sec. 7.6, 7.7** (Ch. 11)

* Old: "Two more commitments. One update per Planck time gives a clock rate of about 1.85 times ten to the forty-three hertz, and a ceiling near nine times ten to the forty-two hertz, energies of order the Planck energy. No physical wave or particle should exceed it. And the flat per-node vacuum cost predicts dark energy with w equal to minus one exactly. The paper states that a confirmed time-varying dark energy, as hinted by recent DESI results, would rule it out."
* New: "Two more commitments. The network's clock rate sets a hard frequency ceiling, at energies of order the Planck energy, about five and a half times the Planck energy in the paper's estimate. No physical wave or particle should exceed it. And the flat per-node vacuum cost commits the model to dark energy with w equal to minus one exactly. The paper states that a confirmed time-varying dark energy, as hinted by recent DESI results, would rule it out."
* Why: Tick-number removal: the Hz figures (1.85e43, 9e42) are dropped; the paper now has f_tick about 3.2e43 and f_max about 1.6e43 Hz.

**C-42. EDIT cues 426 (34:59), re-voiced · Sec. 9** (Ch. 12)

* Old: "The list of open problems has grown to twenty-seven."
* New: "The list of open problems stands at twenty-six: nineteen on the client side and seven on the server side."
* Why: Count in Sec. 9 (items 1-19 and S1-S7).

**C-43. EDIT cues 427–428 (35:02), re-voiced · Sec. 9 (S1)** (Ch. 12)

* Old: "Among the most central: derive the Born read-out rule rather than postulate it, now narrowed to why the ledger carries a complex Hilbert-space structure;"
* New: "Among the most central: derive the Born read-out rule, whose remaining assumption is the energy-share read, rather than postulate it;"
* Why: Old 'narrowed to why the ledger carries a complex Hilbert-space structure' replaced.

**C-44. EDIT cues 433–436 (35:29), re-voiced · Sec. 9 (OP 7, 8; S7)** (Ch. 12)

* Old: "New items include: deriving the factor of two in light bending, and beta and gamma for Mercury, from one node rule; deriving the saturation cap and minimum black-hole mass; coupling chiral modes to the weak gauge field; and deriving the cosine-squared odds of the shared record."
* New: "Items now addressed at toy level include the factor of two in light bending, and beta and gamma for Mercury, through a load-first link rule; they are still not derived from a full node rule. The cosine-squared odds of the shared record are reproduced with the energy-share read assumed, not derived."
* Why: Old text listed these as new open items to derive.

**C-45. CUT cues 439–444 (35:58 to 36:27) · Sec. 9** (Ch. 12)

* Old: "The paper closes with a methodological note. To stay falsifiable, server-side explanations are reserved for regimes where known physics fails or is silent: quantum correlations and measurement, Planck-scale structure, and black-hole interiors. Where established client-side physics already explains a phenomenon, the ledger reinterprets it but does not replace it. As the paper puts it, a framework that can attribute anything to the server would predict nothing."
* New: none (cut). Methodological note. Stays in the paper. Optional trim, taken.


## 3.2 On-screen changes that are not narration cues (long explainer)

Figure and section labels are matched to the figure's **caption**, because the old slide numbers did not match even the 29 Oct paper. Old numbers are the slide labels in the v3 script.

| Time | Old on-screen label or slide | New |
|---|---|---|
| 2:32 | entropy formula slide "S = kA / 4 l_P squared" | removed (cues 36–43, C-03) |
| 3:43 | "paper Fig. 6" | "paper Fig. 6 (simple cubic illustration, not the BCC grid)" |
| 4:18 | slide "c = a/τ = ℓ_Pl/t_Pl" | "c realised inside a direction-dependent hop limit of one node per tick (about 1.01c along axes, about 1.75c along corner links; simulation result, Sec. 6.1)" |
| 16:23 to 18:58 | Bekenstein-Hawking bound slides, 2.2-bit cube | two-line text card and a cable-count versus volume sketch (Sec. 6.5), no new numbers |
| 22:51 | "paper Fig. 12" | "paper Fig. 15" (Binder cumulant) |
| 23:50 | "paper Fig. 13" | "paper Fig. 16" (homing the Higgs knob) |
| 26:25 | "paper Fig. 15, Sec. 6.14" | "paper Fig. 18, Sec. 6.12" |
| 26:59 | "paper Fig. 17, Sec. 6.14" | "paper Fig. 20, Sec. 6.12" |
| 27:31 | "Sec. 6.18" | "Sec. 6.13" |
| 28:12 | "paper Fig. 19, Sec. 6.15" | "paper Figs. 12 and 13, Sec. 6.4" |
| 30:05 | "Sec. 6.17" | "Sec. 6.18" |
| 30:36 | "paper Fig. 20" | "paper Fig. 21", image `/workspace/paper_bhcap_pernode_draft_20261128/node_cap.png` (sha256 ae23aad0b32d61bef638b821efda6d179b2b62b3d3c580f8519a9076595eb761; identical to page 66 of the `d30595ff` PDF) |
| 32:38 | "Sec. 6.15" | "Secs. 6.1, 6.15, 7.8" |
| 31:42 | any slide for the generic linear-dispersion formula (cues 387–390) | removed with those cues |
| 33:55 | small-sources slide | removed with cues 412–418 |
| 35:58 | any slide for the methodological note (cues 439–444) | removed with those cues |
| 36:27 | summary slide | unchanged |

Figures 1, 4 and 7 keep their labels. The slides using Figs. 15, 16, 18 and 20 are the same drawings as before with new numbers: re-extract at the same resolution from the `d30595ff` PDF.

## 3.3 What stays, what is re-voiced, trims and runtime

* **Re-voiced (EDIT) old cues:** 3, 30, 36–43, 57, 59, 63–64, 98–100, 118–120, 151–162, 163–170, 181–183, 187–190, 196–197, 206–209, 216–238, 263–264, 308–314, 324–325, 332–333, 334, 340, 343–344, 345–346, 349, 356–357, 368–379, 397–404, 405, 419–424, 426, 427–428, 433–436. That is 132 of 453 old cues.
* **Inserted (new, re-voiced):** after 100 (C-08), after 195 (C-18), after 322 (C-27).
* **Cut:** cues 111–114, 128–139, 176–180, 184–186, 256–262, 266–269, 292–295, 387–390, 412–418, 439–444. That is 56 cues.
* **Kept unchanged, with existing audio:** cues 1–2, 4–29, 31–35, 44–56, 58, 60–62, 65–97, 101–110, 115–117, 121–127, 140–150, 171–175, 191–195, 198–205, 210–215, 239–255, 265, 270–291, 296–307, 315–323, 326–331, 335–339, 341–342, 347–348, 350–355, 358–367, 380–386, 391–396, 406–411, 425, 429–432, 437–438, 445–453.
* **Runtime estimate:** old 37:08 (2229 s). Cut 276 s, replaced old narration 669 s, new narration 693 s (at the video's own rate of about 2.5 words per second). **New estimate about 32:56** (a saving of about 4 min 12 s). New text totals about 1723 words. The estimate is not exact: cues 115–120 carry compressed timestamps in the old srt, so I counted words there.
* **Audio.** Re-voice only the cues marked EDIT or INSERT, and keep the existing audio on every unchanged cue, if the narration can be cut at cue boundaries. If the narration is one file and cannot be split, regenerate the whole track from the new script, including the unchanged text (that text itself does not change).
* **Subtitle file:** regenerate `space_ledger_long_v4.srt` from the new script. Cue numbers renumber after the cuts. All cue numbers in this document are the **old** v3 numbers.
* **Script PDF:** regenerate `space_ledger_long_v4_script.pdf` (header: "current 86-page version, `d30595ff`"; chapter timestamps recomputed after render).

# 4. The other videos

## E1. Short explainer v4 (3:25): NEW UPLOAD (as v5), old one unlisted

Repo: `video/space_ledger_explainer_v4.mp4`, script `space_ledger_script_v2.pdf`. I found no claim that conflicts with the paper (checked line by line against the `d30595ff` text). Changes:

1. **Visual:** redraw the grid scenes only (0:24 to 0:56) on BCC (section 2.4). The double-slit opening scenes are not redrawn.
2. **Narration 2:26, old:** "If each node carries at most about one Planck mass of workload, curvature stays finite. The singularity at a black hole's center becomes a candidate finite core, while everything outside is unchanged." **New:** "If the workload each node can carry has a cap, curvature stays finite. The cap value is a placeholder, not derived. The singularity at a black hole's center becomes a candidate finite core, while everything outside is unchanged." On-screen old: "If each node carries at most about one Planck mass of workload, curvature stays finite." New: "If each node's workload is capped, curvature stays finite." (Sec. 6.18: the placeholder cap is about one Planck mass; the recommended form is a frame-independent curvature cap.)
3. **Narration 2:40, old:** "...a hard frequency ceiling near the Planck energy..." **New:** "...a hard frequency ceiling of order the Planck energy..." On-screen old: "frequency ceiling ~ Planck energy" New: "frequency ceiling: order of the Planck energy". (Sec. 7.6: about 5.5 E_P, "of order, not exactly".)
4. **Description** (section 5.1): "cells" → "nodes".
5. Kept as is: 0:38 "nothing in it travels faster than light" (Sec. 1.1, 6.1: the client side never exceeds c); the Born-rule wording at 1:14 ("a postulated read-out samples one outcome with Born-rule odds ... the rule itself is still not derived"); the Bell toy at 1:40 ("The odds were put in by hand, so this checks consistency, not the Born rule"); Mercury at 2:04 ("about 43 arcseconds per century ... It remains a hypothesis"); "Honest Status" (3:08).
6. Not added: the shared budget, b, C5(a), anything on the four-component node (stripped down).

## E3. Photon in a lattice (38 s): DESCRIPTION ONLY now; re-render decided at the render check

README caption (already fixed at `5be794a`) described this video as "a wave packet advancing one cell per tick". The animation itself probably still shows that. I cannot check the render code (it is not in the repo). Per your answer, the description is fixed now (section 5.2), and whether a re-render is needed is decided at the render check: if the packet front crosses the BCC grid at one node per tick in every direction, re-render as a new upload with the front advancing at c (isotropic, about one axis cell of a/2 per tick) and caption "Packet front at the realised light speed c (Sec. 6.1)". On-screen text today has no speed claim, so nothing else changes until that check.

## E4. Expansion between galaxies, E5. Higgs ripple: KEEP (repo files)

Checked against Sec. 6.19 ("busy nodes do not expand"; insertion is a server-side event; mechanism open) and Sec. 6.10 (Higgs value as a cooled, fixed rate card). No change.

## E6. Light slowing (42 s): REPO FILE ONLY, re-render in the repo

Sec. 6.12: "c/n is the speed a distant observer infers (a coordinate delay); light measured locally still moves at c" (Secs. 1 and 6.1). Old on-screen text appears many times (every 2 s from the OCR), so replace each occurrence:

| Old | New |
|---|---|
| "Neutron star surface: ~0.6c" | "Neutron star surface: slower than c to a distant observer" |
| "nodes tick slower under load (server side)" | "nodes tick slower under load (server side); light measured locally still moves at c" |
| "Slowdown with two different causes: Server side: slower node ticks. Client side: re-radiating atoms." | "Slowdown with two different causes: Server side: slower node ticks, seen by a distant observer (locally c is unchanged). Client side: re-radiating atoms." |

The water (0.75c) and glass (0.67c) panes and the prism "gravity slows all colours equally" pane are standard physics and unchanged. There is no speed number on the neutron-star pane, and no footnote. The paper has no neutron-star figure (Sec. 6.12).

## E7. Cassini (42 s): DESCRIPTION ONLY (on-screen left as is)

Per your 9:36 PM ET answer, the picture is left as is: no re-render, and the phrase "each costing more to cross" is not added on screen. The on-screen line "Ledger model: loaded nodes near the Sun tick slower. A signal crossing slow-ticking links arrives later (Shapiro delay)" is correct as far as it goes.

The description-only edit from v1 still stands. The current YouTube text says "This animation shows the signal slowing as it passes close to the Sun and speeding up as it leaves" and "the Sun's load makes nearby lattice nodes tick slower." That wording is a change of words only, and it conflicts with Sec. 6.12 (a distant observer sees a delay; measured locally, light still moves at c). New description: section 5.3. The numbers (γ − 1 = (2.1 ± 2.3)×10⁻⁵ Cassini; lattice (0.4 ± 1.3)×10⁻⁵) match Sec. 6.13 and stay.

## E8. Light bends from node congestion (80 s): NEW UPLOAD, old unlisted

Changes: BCC re-skin of the existing animation, the added caption, and the bars labelled schematic (section 2.4). The weak-bend retest numbers are not re-run on BCC. The 1/b claim and "Rigid grid. Congestion, not bent geometry." are consistent with Sec. 6.12 and stay. New description: section 5.4. Source: Sec. 6.12 "Independent check" ("clock slowdown alone yields the Newtonian 0.875 arcsec, while clock slowdown plus an equal extra routing cost per hop yields 1.751 arcsec").

## E10, E14, E15, E16. Tick-number removal: NEW UPLOADS

Delete the on-screen tick label exactly as listed in section 2.1. Nothing else changes in the pictures or sounds (all four have synthesized sound only and no narration). Claims still match the paper: E10 "paper sim: 2.822 ± 0.007" and "quantum max 2√2 ≈ 2.83" (Sec. 5.5); E14 one decohere() after many redraw() calls (Sec. 3.3); E15 reversible redraw(), committed records only grow (Sec. 3.5); E16 "1 in 2 million" (Sec. 6.9). The on-screen API names (`entangle()`, `decohere()`, `redraw()`) are all in the paper's API list (Sec. 9, "API-only coupling"), so no renaming. New descriptions for E10, E14, E15: section 5.5. E16 has no tick text in its description, so it is unchanged.

## E9, E11, E12, E13, E17, E18, E19: KEEP

No change. E12's on-screen numbers (fringe spacing 358 sites vs λL/d = 383, visibility 0.92, first zero at d = 115) are toy numbers consistent with Sec. 7.8's coherence check. E13 is standard optics. E17 says "12 cells per unit", meaning simulation grid cells and not BCC nodes. E18 and E19 already say "not predicted" / "not a calculated prediction" where needed.

# 5. New YouTube descriptions

None contains a less-than or greater-than character (checked by script). Unchanged lines are copied exactly from the current descriptions; changed sentences are in the left column of section 4 and 2.1.

## 5.1 E1 (new upload)

```text
A short, general-audience explainer of the white paper "The Quantized Space-Ledger" by Edmond Ying. The paper pictures space as a lattice of many simple nodes, each holding local state and updating only from its neighbors, like a shared ledger. Using a client-server analogy, it gives a new way to picture light, gravity and quantum effects.

This is an illustration of a proposed model, not established physics.

Paper, script and materials: https://github.com/edmondying-hash/spacetime-ledger
```

## 5.2 E3 (description-only edit)

```text
An animation of a photon traveling through a body-centered cubic (BCC) lattice of space nodes, from the white paper "The Quantized Space-Ledger" by Edmond Ying. In this model, space is made of many simple nodes, each holding local state and updating only from its neighbors. Light is pictured as a pattern handed from node to node, moving at the light speed c that the update rule realises, inside a direction-dependent hop limit of one node per tick (Sec. 6.1 of the paper). Curvature is not bending of nodes shape, but rather increased work load on the rigid nodes, as gravity is a network congestion due to work load which is mass plus energy

This is an illustration of a proposed model, not established physics.

Paper and materials: https://github.com/edmondying-hash/spacetime-ledger
```

## 5.3 E7 (description-only edit)

```text
In 2002 the Cassini spacecraft, on the far side of the Sun, exchanged radio signals with Earth as their line of sight passed just above the Sun's edge. The signals took slightly longer near the Sun, and the measured result matched general relativity: gamma - 1 = (2.1 ± 2.3) × 10^-5 (Bertotti, Iess & Tortora, 2003). This animation shows the extra round-trip delay rising and falling as the signal passes close to the Sun, along with the delay and frequency-shift curves over the pass.

This is an illustration of a proposed model from the white paper "The Quantized Space-Ledger" by Edmond Ying, in which the Sun's load makes nearby lattice nodes tick slower and each link cost more to cross, so a distant observer sees the signal arrive later (measured locally, light still moves at c).

Paper and materials: https://github.com/edmondying-hash/spacetime-ledger
```

## 5.4 E8 (new upload)

```text
Illustration of a proposed model, drawn on the body-centered cubic grid of the paper (a re-skin of a square-grid animation; the bend-versus-distance bars are from that square-grid toy and are labelled schematic). In the Quantized Space-Ledger, the node grid stays rigid; light leans toward mass because nodes near the mass are busier, so their ticks run slower and each link costs more to cross. Slower ticks alone give about half of the full bend; an equal extra routing cost per link gives the full value (toy model; the equal cost is not yet derived from a full node rule, open problem 7). Bend falls off roughly as 1/b with distance (weak-bend retest). White paper: https://github.com/edmondying-hash/spacetime-ledger
```

## 5.5 E10, E14, E15 (new uploads)

E10:

```text
A pump laser hits a BBO crystal and makes an entangled photon pair that flies to two far-apart detectors. In the Quantized Space-Ledger model, the pair is one record on the server, held in superposition. When the detectors read it at their angles, decohere() commits one outcome and the two results come out correlated. Over many pairs, the CHSH value passes the local limit of 2 and settles near 2.82 (quantum max 2√2 ≈ 2.83). 'Spooky action' on the client side is one shared record on the server side, and B's results alone still look random, so no signal is sent.

Illustration of a proposed model. Animation timing is exaggerated.

White paper and source: github.com/edmondying-hash/spacetime-ledger

#physics #quantum #entanglement
```

E14:

```text
Light spreads out smoothly like a wave, yet a detector always registers a single click. In the Quantized Space-Ledger model, the server runs many local redraw() updates as the photon spreads, then one decohere() commits a single outcome, recorded in the nearby nodes. Client sees: smooth light, then a click. Server does: many redraw() calls, then one decohere().

Illustration of a proposed model. Animation timing is exaggerated.

White paper and source: github.com/edmondying-hash/spacetime-ledger

#physics #quantum #measurement
```

E15:

```text
Why does time only run one way? In the Quantized Space-Ledger model, ordinary updates (redraw()) are reversible, but every detection (decohere()) commits an outcome to a record that only grows. Rewind the motion and it runs back fine. Try to remove a committed record and the chain breaks. Arrow of time = the record only grows.

Illustration of a proposed model. Animation timing is exaggerated.

White paper and source: github.com/edmondying-hash/spacetime-ledger

#physics #arrowoftime #quantum
```

## 5.6 M1: MAsve6q_Yg8 (softened title and description, YouTube only)

The `spacetime` repo is not touched. This edit is to the YouTube title and description only.

**Title.** Old: "3D BCC Spacetime Lattice: Zero-Knob Baryogenesis & 0++ Glueball Mass Gap (Manim 3D)". New:

```text
3D BCC Spacetime Lattice: Baryogenesis and 0++ Glueball Mass Gap, Toy Model (Manim 3D)
```

"Zero-Knob" is dropped. "Toy Model" is added. The rest of the title is kept.

**Description.** Changes: the words "derivations", "first-principles", "zero fitted knobs" and "predicting" are gone. The numbers are kept but described as toy-model results; "predicted" is not used. It states the paper's own position on matter–antimatter asymmetry (Sec. 3.6: open, S4). I cannot check the calculation behind the video (it lives in a different repo), so the new text makes no claim about what is or is not fitted; it points to the code and draft paper for that. Hashtags, links and repo text are unchanged.

```text
Two toy-model calculations on the geometry of an 8-diagonal 3D Body-Centered Cubic (BCC) spacetime lattice. They are exploratory simulations, not established results and not claims of the Quantized Space-Ledger white paper.

1) Baryon asymmetry (eta), toy count: Counting all 8^3 = 512 three-step walks on the 3D BCC crystal isolates 192 non-planar chiral twists (192/512 = 3/8). Combined with 3 spatial axes and a 2-step electroweak loop, this toy calculation gives eps_3D = 2.84e-5 and a ratio eta of about 5.90e-10, which is 3.3% from the Planck 2018 value of 6.10e-10. Which parameters are set by hand is documented in the code and draft paper linked below. This closeness is a consistency check of the toy, not a prediction and not evidence that the model explains the matter-antimatter asymmetry, which remains an open problem in the white paper (Sec. 3.6, open problem S4).

2) Color confinement and 0++ glueball gap, toy simulation: Metropolis Monte Carlo updates around 4-link BCC rhombus plaquettes give an SU(2) area law (chi = 0.268) and an APE-smeared 0++ gap of m / sqrt(sigma) = 2.97 (1306.1 MeV) in this toy, with no mass formula inserted. It is a lattice-toy result, not a derivation from the white paper.

Full Open-Source Code, Preregistered CI & Draft Paper (MIT License):
https://github.com
https://github.com/blob/main/cosmo/bcc_baryogenesis.py
https://github.com/blob/main/bcc/bcc_confinement_wilson.py

#LatticeQCD #Cosmology #Physics #Manim #Python #Baryogenesis
```

# 6. Remaining open questions

None that need an answer before the next review. Two items stay deferred by your decisions and are not questions:

* E3's packet-speed check: a re-render is done only if the check shows the packet advancing one node per tick as if that were c.
* The audio pipeline: re-voice changed cues only; if the narration is one file, regenerate the unchanged text too, with no change to that text.
