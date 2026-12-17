import os

TEXT = """Libre-Inspired Kitchen Perfume (original blend, one 10.00g bottle)
You need cosmetic fragrance oils/absolutes, a 0.01g scale, and a 10ml spray bottle.
Top: lavender oil 0.25g, mandarin oil 0.25g, blackcurrant bud absolute 0.08g, petitgrain oil 0.12g.
Heart: lavender oil 0.15g, orange blossom absolute 0.20g, jasmine absolute 0.15g.
Base: synthetic musk 0.25g, vanilla absolute 0.20g, cedarwood oil 0.12g, synthetic ambergris 0.08g.
Perfumer's alcohol: 8.05g.
1. Weigh base, then heart, then top into the bottle. 2. Add alcohol, cap, shake 1 minute. 3. Macerate in a dark cupboard 14 days, shaking daily for the first 7; test on paper, and rest 2 more days if harsh.
Safety: patch-test one spray inside your elbow and wait 24 hours; do not use if it itches or reddens, or on broken skin.
"""
assert 1 <= len(TEXT.strip()) <= 800

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
