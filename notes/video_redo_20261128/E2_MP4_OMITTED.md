E2 long explainer v5 — source notes
===================================

space_ledger_long_v5.srt is byte-identical to v4
(sha256 738bbfad8264eedc6aa1dfc61d7e81e36c3829712b15dc53c70e7ea77fe08c84).

video/space_ledger_long_v5_script.txt is a plain-text dump of that srt.
No designed script PDF was rebuilt for v5 (v3 in the repo still has
video/space_ledger_long_v3_script.pdf).

content_ch.json + content.py are the chapter/scene source used to
assemble v4/v5. v5 differs from v4 by two visual-only changes:
(1) the S ≤ A/(4 l_P²) formula was removed from the chapter-10
    'Exterior unchanged, finite core' slide;
(2) the cable-count sketch was redrawn as a BCC cell with 8 corner links.
Audio is bit-identical to v4.

The v5 mp4 itself is NOT in this commit. It is 122,915,203 bytes
(117.22 MiB), over GitHub's 100 MB file limit, and the repo does not
use Git LFS. It remains at:

  /workspace/ledger_redo/drafts/E2/space_ledger_long_v5.mp4
  sha256 18b26f6ae1c8e57bb62366cd32b5371de898efb1cf9a792bdc14e7791882b2db
  duration 1924.444 s (32:04.444)

Options for Edmond (do not do these in this commit):
1. Attach the current file to a GitHub Release (Release assets may be
   up to 2 GB; no recompression).
2. Re-encode the video stream only (`-c:a copy` so audio stays
   bit-identical) to land under 100 MB. The in-repo v3 is 73,278,048
   bytes for a *longer* 37:09 video at ~161 kbps video / ~93 kbps
   audio. v5 is ~318 kbps video / ~184 kbps audio. Keeping the
   current audio (~42 MiB) and targeting ~200–240 kbps video would
   come in around 80–90 MB. Needs a separate approval to re-encode.
3. Do not add Git LFS unless Edmond asks; the repo has no
   .gitattributes LFS rules today.
