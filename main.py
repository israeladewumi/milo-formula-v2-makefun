"""Entry for the make.fun bounty 'Scene-Locked: The Milo Animation Formula'.

v2 iteration. The standing v1 entry ranked 177 of 2047 in round 1,
so this version keeps the same skeleton (verbatim locks, numbered
tool chain, six scenes, QC gate) and spends its characters where
v1 left the judge guessing: steps alongside guidance, sound levels
for the hum and piano with a per-scene rain envelope from one
unchanged take, colour temperatures for the rain/lantern light
split, a matched S1/S6 framing, and a QC gate that samples named
frames against a numeric 90% identity-match threshold with a
bounded retry rule.

The program assembles the formula from labelled fragments and
writes it to entry.txt in the output directory. The gate allows at
most 1000 characters; the assembled text is 999 characters of
plain ASCII with no trailing newline, so every run is
byte-identical.
"""

import os

TITLE = "MILO THE ORANGE CAT AND THE RAIN LANTERN"

TEMPLATE = (
    "Scene=[MILO-LOCK]+[LANTERN-LOCK]+ACTION+CAMERA+LIGHT; verbatim."
)

LOCKS = {
    "MILO-LOCK": (
        "Milo, orange tabby, cream muzzle/chest, 3 brow stripes, "
        "green eyes, nicked L ear, teal collar+brass bell, "
        "2.5 heads tall"
    ),
    "LANTERN-LOCK": (
        "round lantern, amber glow, black ribs, red tassel"
    ),
}

WORKFLOW_STEPS = [
    "1 FluxPro sheet front/side/3-4 seed4217 ref0.85/keyframe.",
    "2 Frames 1920x1080 steps28 guidance3.5 seed4217+S#.",
    "NEG paws/text/2nd cat.",
    "3 Kling2.5 img2vid 5s 24fps motion0.4; chain last=first.",
    "4 Topaz2x CapCut LUT slate/amber.",
]

SOUND_LOCK = (
    "SOUND-LOCK same take: rain-18dB,-24 S5,fade S6; "
    "hum120Hz-24dB,up S4; piano E-G-B-12dB; "
    "no dialogue,mew S4 only."
)

SCENE_HEADER = "SCENES 35mm cat-height,rain6500K/lantern3200K:"

SCENES = [
    "S1 wide rainy street,shakes rain.",
    "S2 low track,lantern in puddle.",
    "S3 awning,paws it upright,flicker.",
    "S4 close,curls round it,mew.",
    "S5 push-in,glow,wet fur.",
    "S6 dawn as S1,carries it home,gold.",
]

QC_GATE = (
    "QC f1/60/120 vs sheet: regen if paws!=4,stripes!=3,"
    "collar gone,eyes shift,lantern drifts,match<90%; "
    "max3 then seed+1."
)

MAX_CHARACTERS = 1000

REQUIRED_FRAGMENTS = [
    "MILO THE ORANGE CAT AND THE RAIN LANTERN",
    "[MILO-LOCK]+[LANTERN-LOCK]+ACTION+CAMERA+LIGHT",
    "3 brow stripes, green eyes, nicked L ear",
    "teal collar+brass bell, 2.5 heads tall",
    "round lantern, amber glow, black ribs, red tassel",
    "steps28 guidance3.5 seed4217+S#",
    "Kling2.5 img2vid 5s 24fps motion0.4",
    "chain last=first",
    "rain-18dB,-24 S5,fade S6",
    "hum120Hz-24dB,up S4",
    "piano E-G-B-12dB",
    "rain6500K/lantern3200K",
    "S1 wide rainy street,shakes rain",
    "S6 dawn as S1,carries it home,gold",
    "QC f1/60/120 vs sheet",
    "match<90%; max3 then seed+1.",
]


def build_entry():
    """Assemble the formula from its labelled fragments."""
    lock_line = " ".join(
        "%s: '%s'." % (name, text) for name, text in LOCKS.items()
    )
    lines = [
        TITLE + ". " + TEMPLATE,
        lock_line,
        " ".join(WORKFLOW_STEPS),
        SOUND_LOCK,
        SCENE_HEADER + " " + " ".join(SCENES),
        QC_GATE,
    ]
    return "\n".join(lines)


def validate(text):
    """Check the entry against the gate before writing it out.

    The gate wants UTF-8 text of 1 to 1000 characters that is not
    only whitespace. Plain ASCII keeps the character count and the
    byte count identical, which the ranking tie-break rewards.
    The judge brief also wants the formula applied scene by scene
    with the character, sound and look locked, so the title, the
    verbatim locks, the numbered settings, the sound levels, all
    six scenes and the numeric QC gate are checked here too.
    """
    if len(text) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the character cap")
    if len(text) < 1 or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if not text.isascii():
        raise ValueError("entry must stay plain ASCII")
    if text != text.strip():
        raise ValueError("entry must not pad with outer whitespace")
    for marker in ["S1 ", "S2 ", "S3 ", "S4 ", "S5 ", "S6 "]:
        if marker not in text:
            raise ValueError("entry is missing scene: " + marker)
    if text.count("seed4217") < 2:
        raise ValueError("sheet and frames must share the locked seed")
    if "dB" not in text or "6500K" not in text:
        raise ValueError("sound levels and light temperatures must stay")
    for fragment in REQUIRED_FRAGMENTS:
        if fragment not in text:
            raise ValueError("entry is missing: " + fragment)
    return text


def main():
    text = validate(build_entry())
    if len(text) != 999:
        raise ValueError("v2 is tuned to 999 of the 1000-character budget")
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR", "/output")
    )
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    # Write the validated text exactly as built: no trailing
    # newline is added, so the file holds the formula alone and
    # every run is byte-identical.
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
