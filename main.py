import os
from pathlib import Path

TEXT = "House formula: Santal-inspired parfum, 20% dilution\nConcentrate (20 g). Top: cardamom oil 0.4 g, violet accord 0.6 g. Heart: iris/orris 10% 1.6 g, papyrus accord 2 g, leather accord 1.2 g. Base: sandalwood oil 7.2 g, Atlas cedarwood 3 g, ambroxan 10% 2 g, Iso E Super 2 g.\nWeigh base into amber glass first, add heart, then top; swirl until clear and rest the concentrate 7 days so leather and papyrus knit into the sandalwood. Dilute 20 g concentrate with 80 g perfumer's alcohol (20:80) for 100 g finished parfum.\nMacerate sealed, cool and dark, 4 weeks, shaking every few days; then chill 12 hours and filter if hazy. Expect cardamom-violet lift, powdery iris, dry papyrus-leather, and a creamy ambrox-cedar drydown.\nSafety: verify supplier IFRA maxima, wear gloves, keep from flame/eyes. Patch test one spray on inner forearm; wait 24 hours and discontinue if irritation occurs."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
