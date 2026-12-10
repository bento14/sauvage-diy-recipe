"""Sauvage at Home: One DIY Recipe (make.fun entry).

Writes one short DIY recipe recreating the Dior Sauvage scent at home
from its public notes to /output/entry.txt: Calabrian bergamot on top,
Sichuan pepper, lavender and star anise in the heart, ambroxan and
vanilla at the base — every material with a measurable proportion, the
mixing order, a 4-week maceration, dilution to a 15% EDP, and the safety
notes a home blender needs (patch test, flammable alcohol, ventilation,
storage, bergamot phototoxicity).
"""

from pathlib import Path

ENTRY = """SAUVAGE AT HOME — 30 ml EDP
TOP: Calabrian bergamot oil 24 drops (1.2 ml) — bright citrus opening.
HEART: lavender oil 18 drops (0.9 ml), Sichuan pepper oil 6 drops (0.3 ml), star anise oil 4 drops (0.2 ml) — spicy-floral middle.
BASE: ambroxan 10% solution 30 drops (1.5 ml), vanilla absolute 10% 8 drops (0.4 ml) — warm amber-woody drydown.
90 drops = 4.5 ml concentrate. MIX base-heart-top in an amber bottle, swirl. MACERATE 4 weeks sealed, cool and dark, shaking weekly. DILUTE with 25.5 ml perfumer's alcohol (4.5 + 25.5 = 30 ml, 15%). Chill 48 hours, filter, rest 2 days.
SAFETY: patch-test a drop on your inner arm, wait 24 hours. Alcohol is flammable — no flames, mix with windows open. Store cool and dark, away from children. Bergamot is phototoxic: skip sun right after spraying."""

assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY, encoding="utf-8")
# Round-trip check: the file the judge reads must be exactly the recipe.
assert out.read_text(encoding="utf-8") == ENTRY, "entry.txt differs from ENTRY"
print(f"wrote {len(ENTRY)} characters to {out}")
