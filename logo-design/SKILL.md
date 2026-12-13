---
name: logo-design
description: Design, critique and redesign logos the way top identity studios do — business problem first, one insight, a mark found inside the name or product, built as real vector paths, rendered and tested before it is shown. Use whenever someone wants a logo, wordmark, monogram, symbol, app icon or brand mark designed, redesigned, refreshed, critiqued or compared, asks for logo ideas or concepts, or is naming or branding a new company, product or app — even if they never say "logo".
---

# Logo Design

A logo is a memory asset, not an illustration. Its job: be noticed, be recognised, be owned —
at 16 px and on a billboard, in one colour, for years. Good logos come from **one true insight
expressed as one distinctive move**, not from decoration.

References (read when the step says so):
- `references/process-map.md` — all 14 stages, gates and failure modes
- `references/process-casebook.md` — Slack, Dropbox, Stack Overflow, Airbnb, Resons, HASEN, Gap…
- `references/tech-logo-patterns.md` — what the tech field looks like; where to conform or break

## Modes
| Ask | Mode |
|---|---|
| New logo | Design (below) |
| "What do you think of this logo?" | Critique: score with the rubric in §6, name the single biggest fix |
| Modernise an existing logo | Redesign: do §1 *case for change* + list equity to keep, then Design |

## 1. Brief (fast)
Ask at most 5 questions in one message, or state assumptions and proceed if the user wants speed:
what the business does and for whom · what must change and why (business problem) · 3 words
for how it should feel · competitors · where it lives most (app icon, product UI, signage, pack).
Redesign: also *what must be kept* and *what breaks today*.
**Gate:** you can write the business problem in one sentence. No problem → for a redesign,
recommend keeping the logo (Bierut left Mastercard largely intact).

## 2. Insight (the step most people skip)
Mine in this order, and write down what you find:
1. **The name** — meaning, origin, sound, a letter that can carry the idea (HASEN's A → hare).
2. **The letters** — counters, symmetry, ligatures, a letter that can be cut, flipped, extended.
3. **The product's own vocabulary** — its UI, core action, unit of value (Slack's #, Stack's stack,
   Resons' listening O).
4. **The customer's moment** — what changes for them (Airbnb: belonging).
Only then reach for metaphors. Write **one insight sentence** a stranger could sketch from.
Check the category in `tech-logo-patterns.md` (or the peers the user named): decide what to
**conform** to (legibility, tone) and what to **break** (the cliché).

## 3. Routes → 3 concepts
Generate 8–10 one-line routes that differ in *idea*, not style. Include at least one route that
breaks the category convention. Pick 3 and give each:
- **Name · mark type** (wordmark / letter-mark / symbol+wordmark / emblem)
- **The one distinctive move** (e.g. "the x's crossing stroke becomes a cursor")
- **Insight chain**, ≤5 lines: brief → insight → move → how it becomes a system
Reject any concept whose rationale needs "+" more than once (idea equations average out).

**Banned unless the brief proves otherwise:** AI sparkle/burst, neural-node rings, orbits,
three-dot clusters, initial-in-a-rounded-square, gradient-dependent marks, globe/arrow/swoosh
growth clichés, a generic icon beside default type.

## 4. Build as real vectors
- Build wordmarks from **outlined font paths** with `scripts/logokit.py` (`word()` returns each
  glyph's path), then edit or replace the glyph that carries the move. Never ship live `<text>`.
- Build symbols on a grid from 1–3 primitives (circles, squares, one stroke weight).
- Black first. Match symbol height to cap height or x-height; match symbol stroke to type stem.
- Colour only after the form works in one colour. One brand colour + neutrals is the default.
- Fonts: pick for personality, not default. Geometric sans ≠ automatic. Serif and wide-caps are
  legitimate breaks in tech (see patterns file).

## 5. Look, critique, fix (minimum two loops — non-negotiable)
Drawing in code is drawing blind. After every build:
1. `python3 scripts/logokit.py sheet out.png a.svg b.svg c.svg` and **open the PNG and look**
   (also check nothing is clipped by the viewBox). Setup once: `pip install fonttools uharfbuzz pillow`, `rsvg-convert` (librsvg), and `bash scripts/get_fonts.sh` for open-licence fonts
   (needed for kerning and Indic scripts).
2. Critique each concept against §6 in writing: what is weak *visually* (spacing, weight
   mismatch, awkward joins, illegible at 16 px, looks like X brand).
3. Fix and re-render. Repeat until no red flag remains. Show nothing that fails a red flag.
4. **Kill rule:** if a route still fails after two loops, drop it and promote the next route
   from §3. Don't polish a broken idea.

**Accidental readings** (test runs caught every one of these): no-entry sign (circle + bar),
strikethrough (a bar across letters = "deleted"), crossed-out signal (slash over bars),
UI controls (= menu, toggle switch, refresh arrows), check mark (a lengthened x stroke).
Ask: "If I saw only this shape on a button, what would I think it does?"

**Moves code executes well:** swapping a whole glyph (italic x, coin o, cup u), colour or clip
splits across a word, pairing scripts or typefaces, words set inside a shape, symbols from
2–3 primitives, clean negative space. **Moves code executes badly:** joins between curved
letters (ligatures), bars laid over rounded letters, hand-adjusted curves. Prefer the first
list. If the idea needs the second, say that a type designer should finish the join.

## 6. Scoring rubric (use for self-critique and Critique mode)
Score 1–5 each: **Idea** (is the insight visible?) · **Distinctive** (would it vanish beside 8
peers?) · **Fit** (right tone for business/audience) · **Craft** (spacing, optics, consistency) ·
**Scalability** (16 px, one colour, reversed) · **System** (can it become pattern, motion, UI?).
Red flags (fix before showing): a live-text font; gradient needed to read; detail lost at 32 px;
symbol and type from different worlds; resembles a known logo; banned cliché without a reason.

## 7. Present (checkpoint — stop here)
- Default **three concepts, ordered safe → adventurous → bold**, each with name, move, chain,
  score, and the test sheet. Say which you recommend and why. Use **one** concept only when the
  brief is tight and the user asked for your single best answer.
- Re-state the brief in one line first. Black and white before colour.
- Then stop and ask which direction to develop. Don't build the full kit before a choice.
- Remind once (briefly) that a professional trademark search is needed before launch.

## 8. After a direction is chosen
Refine (another two loops), then deliver: SVG (full, mark-only, mono black/white), PNG sizes,
favicon/app icon, clear-space and minimum size, colour values, type pairing, and 3 applications
that fit where the brand lives. Note how the move extends into a system (pattern, motion, UI
states). For redesigns, include a one-paragraph *case for change* for launch.

## Judgement notes
- **Day-one dislike is normal** — people prefer the familiar. Judge against the brief, not taste.
- **Hold vs revert** after launch: hold if there was a case for change and equity was kept
  (Slack, Airbnb); revert if neither (Gap, Tropicana).
- **Don't promise business metrics** from a logo; promise distinctiveness and consistency.
- **Can't do here:** legal clearance, real user testing. Say so; suggest unbranded
  recognition tests (fame/uniqueness) after launch.
