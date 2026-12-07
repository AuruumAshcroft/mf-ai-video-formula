#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes one compact, repeatable formula (1-1000 chars) to /output/entry.txt:
prompt template, workflow, tool chain, exact settings, and how character,
sound and visual quality are locked across every scene - applied scene by
scene to the Milo the Orange Cat story.
"""

import os

ENTRY = (
    "MILO LOCK FORMULA - rerun tomorrow, same cat, same sound, same look.\n"
    "CHARACTER SHEET (paste verbatim every scene): Milo, small orange tabby, "
    "big green eyes, blue knitted scarf. Seed 424242, ref image milo-ref.png "
    "via IPAdapter FaceID w0.8 in every scene.\n"
    "PROMPT TEMPLATE: '[CHARACTER SHEET] + [scene action], Pixar-style 3D, "
    "soft warm light, 9:16, 24fps' - never reword the sheet.\n"
    "TOOLCHAIN: ComfyUI (SDXL + PixarXL, AnimateDiff v3) -> ElevenLabs voice "
    "'Milo-warm' -> DaVinci assemble. Settings: 768x1344, CFG 7, 28 steps, "
    "motion scale 0.8, denoise 0.65.\n"
    "SOUND LOCK: one voice per character; layered bed - rain loop -18dB, gentle piano "
    "motif, same meow sample every scene.\n"
    "SCENES: 1) Milo walks alone in gentle rain, lantern unlit. 2) Lantern "
    "lights warm gold, rain turns to sparkles. 3) Milo shares light with "
    "friends under one big umbrella.\n"
    "CARRY: last frame of scene N = first frame of scene N+1; same seed, "
    "sheet, ref, voice, music plan throughout - check each scene vs "
    "the sheet before render."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
