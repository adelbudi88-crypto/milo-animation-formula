#!/usr/bin/env python3
"""make.fun entry - Scene-Locked: The Milo Animation Formula.

Writes the Milo animation formula (candidate A from the verified dossier)
to /output/entry.txt, byte-identical, no trailing newline.
Entry text: 992 characters (996 bytes UTF-8), verified byte-identical to
dossier candidate A; seed 8817 and "cold open" re-checked 0x in the field
before the final write (81 new entries since the dossier census).
"""

import os

ENTRY = """MILO FORMULA — Scene-Locked
LOCK (verbatim every scene): "Milo, small orange tabby, amber eyes, white chest patch, round ears, head:body 1:1.2, teal scarf."
NEG (never): extra limbs, morphing stripes, scarf loss, patch change, text, watermark, warped lantern.
SCENES (5s, 16:9, 24fps): 1 Cold open — Milo shakes rain off under awning, wide. 2 Noses brass lantern in puddle, close-up. 3 Carries lantern home, tracking. 4 Storm peaks, low angle. 5 Lantern lights dark doorway, push-in. 6 Dawn, rain eases, Milo curls beside lantern, pull-back.
SOUND LOCK: rain -18dB + hum 220Hz -24dB + piano 72bpm C-major, every scene; Foley per scene (splash, clink, creak); no dialogue; one narrator, S1+S6 only, same voice.
WORKFLOW: Flux stills, seed 8817, first frame = locked Milo still > Kling 2.1 img2vid 5s, motion 4, CFG 6 > Topaz 1080p > DaVinci teal-amber LUT > Audacity mix, duck rain -3dB under narration. QC: freeze-frame every scene; reject any LOCK/NEG breach, reroll same seed + first frame."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
