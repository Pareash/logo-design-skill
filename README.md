# Logo Design Skill

A skill for Claude (and other agents that support Agent Skills) that designs logos the way top identity studios do:
**business problem first, one insight, a mark found inside the name or product, built as real vector paths,
rendered and checked before it is shown.**

## Why another logo skill?
Most AI logo output looks the same: a letter in a rounded square, a sparkle for AI, a cup with steam for coffee.
That happens when the process starts from shapes. This skill starts where good studios start:

1. **Case for change / business problem** — no reason to change, no redesign.
2. **Insight** — mined in order: the name → its letters → the product's own vocabulary → the customer's moment.
3. **Three concepts, each with one distinctive move** and a short insight chain (brief → insight → move → system).
4. **Real vectors** — wordmarks built from outlined font paths (HarfBuzz shaping, works for Devanagari and other scripts).
5. **Look, critique, fix** — every concept is rendered on a test sheet (light, one-colour on dark, 64/32/16 px) and
   fixed for at least two loops. A kill rule drops routes that keep failing.
6. **Present like a studio** — safe → adventurous → bold, brief restated, black and white first, then stop for a decision.

It also covers what most designers skip: accidental readings (no-entry signs, strikethroughs, UI icons),
distinctiveness testing (fame and uniqueness), trademark clearance, stakeholder feedback, and launch backlash.

## What's inside
```
skills/logo-design/
├── SKILL.md                         the workflow, rules, rubric
├── references/
│   ├── process-map.md               14 stages from case-for-change to measuring, with gates and failure modes
│   ├── process-casebook.md          Slack, Dropbox, Stack Overflow, Airbnb, Resons, Recraft, Gap… what they teach
│   └── tech-logo-patterns.md        a field study of ~76 tech logos: conventions, symbol families, where to break
├── scripts/
│   ├── logokit.py                   outline fonts to paths, edit single glyphs, render, build test sheets
│   └── get_fonts.sh                 downloads open-licence (OFL) Google Fonts used in examples
└── examples/
    └── test-run-1-concepts.png      15 concepts from 5 test briefs, with tests
```

## Install

### Claude.ai (web, desktop, mobile)
1. Download **[logo-design.zip](logo-design.zip)** from this repo (click it, then the download button).
2. In Claude, make sure **Settings → Capabilities → Code execution and file creation** is on.
3. Go to **Customize → Skills**, click **+**, then **Create skill → Upload a skill**, and choose the ZIP.
4. Toggle the skill on. Claude uses it automatically when you ask for a logo.

Team/Enterprise: an owner must enable Skills and code execution in organization settings first.
Skills enabled on Claude.ai also sync to Claude Code when you sign in with the same account.

### Claude Code — straight from this repo (recommended)
Inside Claude Code, run:
```
/plugin marketplace add Pareash/logo-design-skill
/plugin install logo-design@pareash-skills
```
Updates arrive with `/plugin marketplace update pareash-skills`.

### Any agent (Claude Code, Cursor, Codex, Copilot, Gemini CLI…) — one command
```bash
npx skills add Pareash/logo-design-skill
```

### Manual
```bash
git clone https://github.com/Pareash/logo-design-skill
cp -r logo-design-skill/skills/logo-design ~/.claude/skills/
```

### Script requirements (Claude Code / local use)
```bash
pip install fonttools uharfbuzz pillow
# librsvg:  apt install librsvg2-bin   |   brew install librsvg
bash <skill folder>/scripts/get_fonts.sh
```
Note: GitHub's green "Download ZIP" button gives the whole repo, which Claude.ai won't accept
as a skill. Use `logo-design.zip` instead.

## Use
Just ask: *"Design a logo for Kosh, a cash-flow app for Indian small businesses."*
Or critique: *"What's wrong with this logo?"* · Redesign: *"Modernise our logo, keep what people recognise."*

## Test run
5 briefs (AI analytics SaaS, SME fintech, chai café, dev-tool redesign, battery storage), 3 concepts each, 15 total,
each refined over 2–3 render-and-critique loops. The loops caught 5 accidental readings before anything was shown.
Known limit: joins between curved letters (custom ligatures) are still crude when drawn in code — the skill steers
away from those moves or flags them for a type designer.

## Limits
- Not legal advice. A professional trademark search is needed before launch.
- No real user testing; the skill recommends unbranded recognition tests after launch.
- Brand names in the references are cited for study under their owners' rights; no logos are included.

## Credits
Research drew on public case studies (Pentagram, Collins, Koto, DesignStudio), Behance's curated galleries,
profiles.gallery, and Ehrenberg-Bass research on distinctive brand assets. Inspired in part by
[kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill).

## License
MIT — see LICENSE.
