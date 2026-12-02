# Ohuhu Honolulu² S (brush + soft chisel): smallest set combo with Skin 36

Files: `sets.json` (color codes per set, transcribed from Amazon swatch cards), `analyze.py` (every combo that includes Skin 36), `results.txt` (output).
Prices are ohuhu.com regular prices (Dec 2026); Amazon prices vary.

## How the sets relate
- **Basic 48 ⊂ Basic 72 ⊂ Basic 120.** Never buy two of these together; the bigger one already contains the smaller.
- **Basic 104 and Basic 120 share no colors.** 104 is the second half of the basic range.
- **Mid-tone 48 shares nothing with any other set.** It is pure added value.
- Pastel 48 (Blossoming) overlaps heavily with 104 (25 colors) and somewhat with 72/120.
- Skin 36 overlaps: 120 → 12 dupes, 72 → 5, 48 → 4, Pastel/104 → 3, Mid-tone → 0.
- Skin 36 + Mid-tone + 104 + 120 = 293 unique for $299.96. That is about the same as the 320 set ($299.99, sold out).

## Best combos by price (each line adds more unique colors than anything cheaper)
| Price | Unique | Dupes | Combo |
|---|---|---|---|
| $89.98 | 84 | 0 | Skin 36 + Mid-tone 48 |
| $89.98 | 80 | 4 | Skin 36 + Basic 48 *(not on the frontier, but see review)* |
| $109.98 | 103 | 5 | Skin 36 + Basic 72 |
| $139.98 | 137 | 3 | Skin 36 + Basic 104 |
| $149.98 | 144 | 12 | Skin 36 + Basic 120 |
| $159.97 | 151 | 5 | Skin 36 + Mid-tone 48 + Basic 72 |
| $189.97 | 185 | 3 | Skin 36 + Mid-tone 48 + Basic 104 |
| $199.97 | 192 | 12 | Skin 36 + Mid-tone 48 + Basic 120 |
| $209.97 | 204 | 8 | Skin 36 + Basic 72 + Basic 104 |
| $259.96 | 252 | 8 | Skin 36 + Mid-tone 48 + Basic 72 + Basic 104 |
| $299.96 | 293 | 15 | Skin 36 + Mid-tone 48 + Basic 104 + Basic 120 |

## Subjective review (from the swatch photos)
**Skin 36 alone** has only yellows, oranges, browns and one pink (R16). It has no cool colors, no greys and no black.

**+ Mid-tone 48 ($89.98, most unique colors for the money).** It is missing a lot in practice:
- It has no black and no real darks: no navy, no deep green, no wine red.
- It has almost no light tints.
- It gives one middle value per hue, so you can't do light→mid→dark blends outside skin.
- Many of its colors are dusty or muted (E19, E97, YG36, Y413, CG28).
- Good as an *add-on*, weak as the only colour set.

**+ Basic 48 ($89.98).** It has 4 fewer unique colors but is the better standalone pick:
- It has black (120), navy V416, deep greens (G312/G315), wine R514 and strong primaries.
- Weak points: few light tints and only 4 greys.
- No real light blue, light green or pale grey, so skies, highlights and shadows are limited.

**+ Basic 72 ($109.98): recommended minimum.** For $20 more than the 48 it adds exactly those missing lights and greys:
- Light blues: BV31, B02.
- Light greens: G43, YG06.
- Cream: E22.
- Greys: GG03, GG05, GG10, WG26, WG27, CG17.
- It also adds extra steps in blue-green and red (B114, BG212, G112, G113, R013, R46).
- Together with Skin 36 every hue family has at least a light, a mid and a dark. Nothing important is missing for general illustration.

**+ Basic 120 ($149.98).** It adds more blue-greys and dark greys (BGY18–38, WG37, GG15/16), more pinks and violets, and dark blues. 12 colors repeat Skin 36, so you pay for dupes. Worth it if you draw a lot of landscapes or night scenes. Otherwise it's a diminishing return over the 72.

**+ Basic 104 ($139.98).** On a closer look it covers every common hue family. It is not just a supplement.
- **Has:** a near-black (WG38), bright yellows (Y17, Y19), bright oranges (YR015, YR213), reds (R016, R112, R212), magenta (RV310), strong blues (BV015, BV312, B015), purples (V013, V112) and plenty of browns.
- **Weak spots:** no very dark navy, no bright grass green (its greens lean teal or olive) and few dark cool greys.
- It leans light and muted overall.

**Mid-tone 48 as a third set (Skin + Mid-tone + 72 = $159.97, 151 unique).** This is the best "step up" option because it has zero dupes. It fills in the middle values between the 72's lights and darks, which makes blending smoother. Pastel 48 is a poorer add-on, because it mostly duplicates lights the 72/104 already have.

### Bottom line
- **Cheapest that isn't missing anything essential:** Skin 36 + Basic 72, $109.98.
- **Absolute cheapest:** Skin 36 + Basic 48, $89.98. You'll notice the missing light blues, greens and greys.
- **Next upgrade:** add Mid-tone 48 (+$49.99, zero overlap).

## Caveats
- The 104 swatch card is handwritten. Uncertain reads: Y59, YR511, YR015, BG011.
- Sets on ohuhu.com that weren't checked because their codes are only in images: Skin 24, Gray 36, Illustration 60, 96 Pastel, 168, 216. The 168 or 216 might beat these combos.

## Update: Sweetness pastel + Ohuhu nesting chart
- Added Pastel 48 (Sweetness) to `sets.json`. It shares no codes with any other set I have.
- Ohuhu's chart says 168 = 120 + Sweetness, 216 = 168 + Mid-tone, 320 = 216 + 104, and 96 Pastel = Sweetness + Blossoming.
- The data checks out: 120 + Sweetness + Mid-tone + 104 gives exactly 320 distinct codes, and 21 Skin 36 colors fall outside the 320, as the chart says.
- One mismatch: the chart says 2 Blossoming colors are outside the 320, but the data gives 3 (Y03, YR05, YR56). The likely cause is a misread on the handwritten 104 card ("Y05" may really be Y03).
- **Baseline (Skin 36 + 120 + Sweetness):** 192 unique colors with 12 duplicates, all from 120 vs Skin. Buying it as Skin 36 + Basic 168 is the same 192 colors for $189.98 instead of $199.97.
