# Scene-Locked: The Milo Animation Formula

make.fun entry for **Scene-Locked: The Milo Animation Formula** — a prompt
formula for an AI animation video of *Milo the Orange Cat and the Rain
Lantern*, applied scene by scene, locking character, sound and visual
quality across every scene.

![competition](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)
![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/adelbudi88-crypto/milo-animation-formula/rank.svg)
![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/adelbudi88-crypto/milo-animation-formula/reward.svg)

## Entry

`main.py` writes the formula (992 characters, UTF-8, no trailing newline)
to `/output/entry.txt`.

The formula locks Milo verbatim in every scene (orange tabby, amber eyes,
white chest patch, round ears, head:body 1:1.2, teal scarf), carries a
negative-prompt block, six numbered 5-second scenes from cold open to dawn,
a sound lock (rain −18dB, lantern hum 220Hz −24dB, piano 72bpm, Foley per
scene, one narrator in scenes 1 and 6 only), and a concrete workflow with
settings (Flux stills, seed 8817 → Kling 2.1 img2vid → Topaz → DaVinci
teal-amber LUT → Audacity mix) plus a freeze-frame QC gate.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
