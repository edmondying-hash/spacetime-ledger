# YouTube titles and descriptions (drafts for review)

Nothing in this file has been uploaded or published. Titles for E1, E3, E7, E8, E10, E14 and E15 are unchanged from the current YouTube listings. Only M1 (MAsve6q_Yg8) has a new title. Descriptions are the approved NEW_SENTENCES_v2 texts.

## E1 (LS9CcIY-Vsk) — new upload

Title:

The Quantized Space-Ledger, Explained | A New Way to Picture Space, Light and Gravity

Description:

A short, general-audience explainer of the white paper "The Quantized Space-Ledger" by Edmond Ying. The paper pictures space as a lattice of many simple nodes, each holding local state and updating only from its neighbors, like a shared ledger. Using a client-server analogy, it gives a new way to picture light, gravity and quantum effects.

This is an illustration of a proposed model, not established physics.

Paper, script and materials: https://github.com/edmondying-hash/spacetime-ledger

## E3 (k8QtwZfWCCk) — description-only edit

Title:

How a Photon Moves Through a Lattice of Space | Quantized Space-Ledger

Description:

An animation of a photon traveling through a body-centered cubic (BCC) lattice of space nodes, from the white paper "The Quantized Space-Ledger" by Edmond Ying. In this model, space is made of many simple nodes, each holding local state and updating only from its neighbors. Light is pictured as a pattern handed from node to node, moving at the light speed c that the update rule realises, inside a direction-dependent hop limit of one node per tick (Sec. 6.1 of the paper). Curvature is not bending of nodes shape, but rather increased work load on the rigid nodes, as gravity is a network congestion due to work load which is mass plus energy

This is an illustration of a proposed model, not established physics.

Paper and materials: https://github.com/edmondying-hash/spacetime-ledger

## E7 (G36dtMsh5UU) — description-only edit

Title:

Cassini Radio Signal Delay Near the Sun (Shapiro Delay) | Quantized Space-Ledger

Description:

In 2002 the Cassini spacecraft, on the far side of the Sun, exchanged radio signals with Earth as their line of sight passed just above the Sun's edge. The signals took slightly longer near the Sun, and the measured result matched general relativity: gamma - 1 = (2.1 ± 2.3) × 10^-5 (Bertotti, Iess & Tortora, 2003). This animation shows the extra round-trip delay rising and falling as the signal passes close to the Sun, along with the delay and frequency-shift curves over the pass.

This is an illustration of a proposed model from the white paper "The Quantized Space-Ledger" by Edmond Ying, in which the Sun's load makes nearby lattice nodes tick slower and each link cost more to cross, so a distant observer sees the signal arrive later (measured locally, light still moves at c).

Paper and materials: https://github.com/edmondying-hash/spacetime-ledger

## E8 (M6qappv3EcA) — new upload

Title:

Light bends from node congestion | The Quantized Space-Ledger

Description:

Illustration of a proposed model, drawn on the body-centered cubic grid of the paper (a re-skin of a square-grid animation; the bend-versus-distance bars are from that square-grid toy and are labelled schematic). In the Quantized Space-Ledger, the node grid stays rigid; light leans toward mass because nodes near the mass are busier, so their ticks run slower and each link costs more to cross. Slower ticks alone give about half of the full bend; an equal extra routing cost per link gives the full value (toy model; the equal cost is not yet derived from a full node rule, open problem 7). Bend falls off roughly as 1/b with distance (weak-bend retest). White paper: https://github.com/edmondying-hash/spacetime-ledger

## E10 (1EXK3BNI3bY) — new upload

Title:

Bell's Theorem: Two Photons, One Record | The Quantized Space-Ledger

Description:

A pump laser hits a BBO crystal and makes an entangled photon pair that flies to two far-apart detectors. In the Quantized Space-Ledger model, the pair is one record on the server, held in superposition. When the detectors read it at their angles, decohere() commits one outcome and the two results come out correlated. Over many pairs, the CHSH value passes the local limit of 2 and settles near 2.82 (quantum max 2√2 ≈ 2.83). 'Spooky action' on the client side is one shared record on the server side, and B's results alone still look random, so no signal is sent.

Illustration of a proposed model. Animation timing is exaggerated.

White paper and source: github.com/edmondying-hash/spacetime-ledger

#physics #quantum #entanglement

## E14 (YXex2b4MpVY) — new upload

Title:

Why Light Arrives as a Click | The Quantized Space-Ledger (Sec. 3.3)

Description:

Light spreads out smoothly like a wave, yet a detector always registers a single click. In the Quantized Space-Ledger model, the server runs many local redraw() updates as the photon spreads, then one decohere() commits a single outcome, recorded in the nearby nodes. Client sees: smooth light, then a click. Server does: many redraw() calls, then one decohere().

Illustration of a proposed model. Animation timing is exaggerated.

White paper and source: github.com/edmondying-hash/spacetime-ledger

#physics #quantum #measurement

## E15 (iqiyiKiIFr8) — new upload

Title:

The Arrow of Time as a Growing Record | The Quantized Space-Ledger (Sec. 3.5)

Description:

Why does time only run one way? In the Quantized Space-Ledger model, ordinary updates (redraw()) are reversible, but every detection (decohere()) commits an outcome to a record that only grows. Rewind the motion and it runs back fine. Try to remove a committed record and the chain breaks. Arrow of time = the record only grows.

Illustration of a proposed model. Animation timing is exaggerated.

White paper and source: github.com/edmondying-hash/spacetime-ledger

#physics #arrowoftime #quantum

## M1 (MAsve6q_Yg8) — title and description only (YouTube only; spacetime repo not touched)

Title:

3D BCC Spacetime Lattice: Baryogenesis and 0++ Glueball Mass Gap, Toy Model (Manim 3D)

Description:

Two toy-model calculations on the geometry of an 8-diagonal 3D Body-Centered Cubic (BCC) spacetime lattice. They are exploratory simulations, not established results and not claims of the Quantized Space-Ledger white paper.

1) Baryon asymmetry (eta), toy count: Counting all 8^3 = 512 three-step walks on the 3D BCC crystal isolates 192 non-planar chiral twists (192/512 = 3/8). Combined with 3 spatial axes and a 2-step electroweak loop, this toy calculation gives eps_3D = 2.84e-5 and a ratio eta of about 5.90e-10, which is 3.3% from the Planck 2018 value of 6.10e-10. Which parameters are set by hand is documented in the code and draft paper linked below. This closeness is a consistency check of the toy, not a prediction and not evidence that the model explains the matter-antimatter asymmetry, which remains an open problem in the white paper (Sec. 3.6, open problem S4).

2) Color confinement and 0++ glueball gap, toy simulation: Metropolis Monte Carlo updates around 4-link BCC rhombus plaquettes give an SU(2) area law (chi = 0.268) and an APE-smeared 0++ gap of m / sqrt(sigma) = 2.97 (1306.1 MeV) in this toy, with no mass formula inserted. It is a lattice-toy result, not a derivation from the white paper.

Full Open-Source Code, Preregistered CI & Draft Paper (MIT License):
https://github.com
https://github.com/blob/main/cosmo/bcc_baryogenesis.py
https://github.com/blob/main/bcc/bcc_confinement_wilson.py

#LatticeQCD #Cosmology #Physics #Manim #Python #Baryogenesis
