# Current status supplement, 2026-11-28

Recorded 2026-11-28 (America/New_York) as a draft for review. This file is progress tracking in the same role as [`CURRENT_STATUS_20261115.md`](CURRENT_STATUS_20261115.md). It does not edit layered plan v3.3 or v3.4, `space-ledger-v2.md`, `space-ledger-v2.pdf`, any hashed L2.0 design or run folder, or the 2026-11-15 supplement. Those earlier files remain contemporaneous records of what was written or run on the dates they name. Where this supplement disagrees with a status line in those files, it supersedes that line only as a record of what has since been accepted or closed. It does not change the scientific design.

Base of this draft: `main` at `fe118ef333afe0954dd0cad8be9148820aa6ef44`.

## C5(a)

C5(a) is closed in the sense Edmond Ying accepted on 2026-11-28: an N-outcome energy-share read has the same odds as any tree of two-outcome energy-share reads, as an algebraic consistency of charge additivity, not as new physics; S1 stays open.

Evidence, in order:

1. Box check `/workspace/C5a_tree_vs_Nchannel_check_20261128/`, write-once. Folder `SHA256SUMS` hash `dcc51f613a46e6a1a23e015eef975e0f438a1ec23f55339c1d46c7ea02a84ef9`. `PREDICTIONS.md` `e4ec4dd869d4721fe117604a1c040cd3b4e35c7effda32275dc4c71655645393`, hashed 08:42:41 EST on 2026-11-28, before any official code. The official attempt ran 08:45:09–08:50:56 EST on the box only (wall 347.1 s, CPU 346.8 s, peak RSS 95.5 MiB). `RESULT.md` `303c887aa7f434f61c8c0cc1b84b934fbd3c5361c3332449cc7116f04d698a0f`. The recorded comparison is exact agreement in rational arithmetic over 2,099,105 evaluations.
2. Edmond's decision, in his words, as relayed in helper's chat and verified in that transcript: "Accept the C5(a) check (SHA256SUMS dcc51f61…84ef9) as a record, read as following from charge additivity, not new physics. Draft a one-sentence Sec. 5.5 note against main 6f9a12ed saying N-outcome reads equal trees of two-outcome reads, which closes C5(a); S1 stays open. Review only, no run, no push."
3. Draft folder `/workspace/paper_C5a_closure_draft_20261128/`, write-once. Folder `SHA256SUMS` hash `903173bd45a69c6d4bee55ee06df650d806cd8a24b36d4383f353296880453bc`.
4. Edmond's decision, in his words, verified in the same transcript: "Accept the C5(a) Sec. 5.5 note (SHA256SUMS 903173bd…53bc) as drafted and push it to main."
5. The sentence is on `main` as commit `53ce01aeaf0e3220e4f0e039da86ef43323f345c` (parent `6f9a12edc101b566c473a795475ac670b143db03`; author date 2026-11-28 14:30:32 UTC, 9:30 AM ET). It remains in the paper at `fe118ef333afe0954dd0cad8be9148820aa6ef44`, as line 359 of `space-ledger-v2.md`:

> An \(N\)-outcome energy-share read has the same odds as any tree of two-outcome energy-share reads, whatever the tree's shape: this is an algebraic consistency of charge additivity over exclusive link channels when the state is unchanged between those successive reads, not a derivation, so it adds nothing to the substrate and closes the question of reads with more than two outcomes; the derivation of the energy-share (Born) weighting itself remains open (S1).

The paper does not use the label C5(a). The sentence closes "the question of reads with more than two outcomes."

## What this does not close

- S1 stays open, as the accepted sentence says.
- The 13 November 2026 read-only audit [`L2_0_C5A_AUDIT.md`](L2_0_design_spacetime_20261113/L2_0_C5A_AUDIT.md) (sha256 `423920fe845e26df1871e0e2a5ebc044c780735919c1df1af3c47ecabf683090`) remains the contemporaneous record of the interface as then written: the §5.5 `read()` call is a two-outcome attribute, and the audit recorded that it was not written as a rule unitary followed by an exclusive link-channel read. That description of the then-existing primitive is not withdrawn. Line 357 of the current paper still states that the pointer-API read uses the \(\cos^2\) odds by hand.
- This supplement does not relabel "C5 overall" from the L2.0 designs. The accepted closure is of the multi-outcome-read question, not a new scoring of the C5(b)–(d) gates or of residual assumption R-d2. Deriving the energy-share (Born) weighting remains S1.
- Later L2.0 work after the 2026-11-15 sync (the r2 design and run, the C1 r2 run, and the accepted L2.0 closure r2), and L2.1–L2.5, are not in this repository at `fe118ef3`. This supplement does not copy those records onto `main`.

## Earlier status lines this supersedes, as current status only

The lines below were accurate as of the dates they were written. They should not be rewritten in place. They are no longer the current status of C5(a).

- [`CURRENT_STATUS_20261115.md`](CURRENT_STATUS_20261115.md) (sha256 `0b1bdd5cbcfcce09c7955a082a8fd85203e75f7e60b529244add82491417c64c`), lines 41–42, on the 14 November 2026 L2.0 runs under design `833f49f2…`: "C5(a) does not pass" / "the primitive issue remains."
- Plan v3.3 line 207 and plan v3.4 line 254 (the L2.0 exit gate), which treat a kept two-dimensional read primitive as a live C5(a) fork. Those plans remain hashed and unsigned-off as written: v3.3 md `89b3972a0af418bfcb260b978842e79dc73945c61ec2bd85fe3a5e7d1785aa39`, v3.4 md `a50dd0a0d5c9304e782d8482905167d797f4973106d9a27326c69572a1e846cf`.
- The L2.0 design of 13 November 2026 and the two run read-outs on `main` under that design, which record C5(a) as not passing on the audit above. Design md `833f49f26418b2267cc0a9b389a46220078b453eebe92cf149145af330077ed9`; original read-out `e02398f9146b18a114212b4ab14b302d25f278472c73c1ccde1b954eb2cc2efa`; code-fix continuation read-out `8d5de40a481cba5d52ddb3eae6f2fd3f329d181255d896c4275899159371d361`.
