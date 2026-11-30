"""Golden Cloud Donuts: one complete recipe for 1 kg of high-protein flour.

Writes the recipe as UTF-8 text to /output/entry.txt (the gate needs
1 to 1000 characters). Deterministic: same bytes on every run.
"""

import hashlib
import os
from pathlib import Path

RECIPE = """Golden Cloud Donuts — 1 kg High-Protein Flour (28 donuts)

Dough: 1000 g high-protein flour, 11 g instant yeast, 120 g sugar, 15 g fine salt, 3 eggs (150 g), 480 g warm whole milk (35°C), 100 g soft unsalted butter.

1. Mix flour, yeast, sugar and salt. Add eggs and milk; knead 8 min, work in butter, knead 8 min more until smooth and elastic.
2. Cover and proof 60-90 min at 26-28°C until doubled.
3. Divide into 28 x 67 g pieces, shape into rings, proof 30-40 min until puffy; a poke springs back slowly.
4. Fry at 175°C, 90 seconds a side, until deep golden; drain on a rack.

Toppings: Vanilla glaze — whisk 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm donuts. Cinnamon sugar — toss warm donuts in 100 g sugar + 2 tsp cinnamon.

Tips: 1. Hold oil at 175°C; cool oil soaks in and turns donuts greasy. 2. Never rush the proof — doubled dough is what makes them rise tall and stay light. 3. Fry 3-4 at a time, cool on a rack so steam escapes, cover once cool to stay soft."""

# Pinned expected output, verified 2026-11-30: two runs, identical bytes.
EXPECTED_SHA256 = "76a2950769b4efa8e64e0de3e8553fa3dc7a7e2021072dd1d31f715f4a819826"
EXPECTED_BYTES = 998


def main() -> None:
    text = RECIPE.strip() + "\n"
    chars = len(text.rstrip("\n"))
    assert 1 <= chars <= 1000, f"entry is {chars} chars, gate needs 1-1000"
    data = text.encode("utf-8")
    if EXPECTED_SHA256:
        assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    if EXPECTED_BYTES:
        assert len(data) == EXPECTED_BYTES
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)
    print(f"wrote entry.txt: {chars} chars, {len(data)} bytes")


if __name__ == "__main__":
    main()
