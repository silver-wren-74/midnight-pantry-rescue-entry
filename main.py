import os

CARD = """MIDNIGHT GARLIC-BUTTER EGG RICE (serves 1, 10 min, one pan)
You need: 180g cold leftover rice, 2 eggs, 1 tbsp butter (or oil),
2 garlic cloves sliced thin, 1 tsp soy sauce, 1/2 tsp sugar,
1/4 tsp black pepper, pinch of salt, 2 tbsp frozen peas,
chilli flakes to taste.
Ratios: rice:egg = 90g:1; butter:garlic = 1 tbsp:2 cloves;
soy:sugar = 2:1. Double everything for two.
1. Beat eggs with salt. Melt butter on medium, fry garlic
30 seconds until pale gold, never brown.
2. Add eggs, scramble soft 45 seconds, push to one side.
3. Add cold rice + peas, break clumps, press flat, leave
60 seconds to toast, then toss 1 minute.
4. Drizzle soy + sugar round the hot pan edge so it
caramelises, add pepper + chilli, toss 20 seconds. Taste.
Pro tip: fridge-cold rice is the secret - warm rice steams
mushy, cold grains stay separate, chewy, crisp-edged.
No peas? Sweetcorn or diced carrot swaps in fine.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CARD)
assert 600 <= len(CARD) <= 950, len(CARD)
print(f"wrote {len(CARD)} chars to /output/entry.txt")
