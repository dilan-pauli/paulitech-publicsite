---
name: Pauli Tech Corp.
description: Systems consulting, Fractional CTO advisory, and managed infrastructure care from Saskatoon, SK.
colors:
  primary: "#38bdf8"
  primary-container: "#0284c7"
  on-primary-container: "#f0f9ff"
  primary-fixed: "#00f3ff"
  on-primary-fixed: "#001f24"
  secondary-fixed: "#c7d2fe"
  secondary: "#818cf8"
  tertiary: "#2dd4bf"
  background: "#080c14"
  surface: "#0c111d"
  surface-container-lowest: "#05080e"
  surface-container: "#131a29"
  surface-container-high: "#1a2336"
  on-surface: "#f1f5f9"
  on-surface-variant: "#94a3b8"
  outline: "#334155"
  outline-variant: "#1e293b"
typography:
  display:
    fontFamily: "Space Grotesk, sans-serif"
    fontSize: "clamp(2.5rem, 5vw + 1rem, 4rem)"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.025em"
  headline:
    fontFamily: "Space Grotesk, sans-serif"
    fontSize: "clamp(2rem, 3.5vw + 0.5rem, 2.5rem)"
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: "-0.015em"
  title:
    fontFamily: "Space Grotesk, sans-serif"
    fontSize: "1.25rem"
    fontWeight: 700
    lineHeight: 1.3
  body-lg:
    fontFamily: "Inter, sans-serif"
    fontSize: "18px"
    fontWeight: 400
    lineHeight: 1.6
  body:
    fontFamily: "Inter, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Space Grotesk, sans-serif"
    fontSize: "12px"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "0.1em"
rounded:
  sm: "4px"
  md: "8px"
  lg: "12px"
  xl: "16px"
  full: "9999px"
spacing:
  unit: "8px"
  gutter: "24px"
  margin: "40px"
  section-y: "80px"
  container-max: "1280px"
components:
  button-primary:
    backgroundColor: "{colors.primary-container}"
    textColor: "{colors.on-primary-container}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "16px 32px"
  button-primary-hover:
    backgroundColor: "{colors.primary-fixed}"
    textColor: "{colors.on-primary-fixed}"
  button-secondary:
    backgroundColor: "{colors.surface-container}"
    textColor: "{colors.on-surface}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "16px 24px"
  button-secondary-hover:
    backgroundColor: "{colors.surface-container-high}"
  button-card:
    backgroundColor: "{colors.surface-container}"
    textColor: "{colors.primary-fixed}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "12px"
  button-card-hover:
    backgroundColor: "{colors.primary-container}"
    textColor: "{colors.on-primary-container}"
  chip-tag:
    backgroundColor: "{colors.surface-container-high}"
    textColor: "{colors.primary}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "4px 10px"
  chip-badge-pill:
    backgroundColor: "{colors.surface-container-high}"
    textColor: "{colors.on-surface-variant}"
    typography: "{typography.label}"
    rounded: "{rounded.full}"
    padding: "6px 16px"
  card-glass:
    backgroundColor: "rgba(15, 23, 42, 0.7)"
    rounded: "{rounded.lg}"
    padding: "32px"
  card-step:
    backgroundColor: "{colors.surface-container}"
    rounded: "{rounded.lg}"
    padding: "24px"
  nav-bar:
    backgroundColor: "{colors.surface-container-lowest}"
    textColor: "{colors.on-surface}"
    height: "76px"
---

<!-- PROVISIONAL: this documents the incumbent look as shipped. The user has flagged it as a snapshot; a redesign aimed at non-technical executives is on the table. Treat rules below as "how it works today", not brand law. -->

# Design System: Pauli Tech Corp.

## Overview

**Creative North Star: "The Night Operations Desk"**

A calm engineer's console after hours. The room is dark, navy rather than black, with a faint blueprint grid under everything. Light appears only where something needs attention: a cyan headline phrase, a glowing primary action, a check mark beside a guarantee. The mood is precise, technical and quietly confident, closer to a monitoring dashboard than a marketing brochure.

Density is moderate to high. Sections are long and full of specifics: technical terms in inline code chips, feature lists with check icons, prices set in display type. The structure is regular and symmetric: a centred section header (icon + uppercase eyebrow, headline, supporting paragraph) above a 2- or 4-column grid of bordered cards. Hierarchy comes from tonal layering and cyan emphasis, not from scale contrast or imagery. There is no photography and no illustration. Material Symbols icons carry all the pictorial load.

This look is a recorded snapshot, not a settled identity. It reads strongly "technical" and suits a technical audience; PRODUCT.md's primary visitor is non-technical. Future work should extend it consistently while it stands, and should not deepen its jargon-heavy, neon-console traits without a deliberate decision.

**Key Characteristics:**
- Dark navy base (`background` / `surface`) with a 40px cyan-tinted blueprint grid across the whole page.
- Cyan is the one real accent: sky blue for emphasis and icons, electric cyan for the hottest moments.
- Frosted glass cards with a brighter top edge and a soft radial "circuit" glow in the bottom-right corner.
- Space Grotesk for headlines and uppercase, wide-tracked labels; Inter for running text.
- Small radii on actions (4px), larger on containers (12px), pills for status badges.

## Colors

A night-mode slate-navy scale lit by one cyan accent family; everything else is incidental.

### Primary
- **Console Sky** (`primary`): the working accent. Section eyebrows, icons, check marks, inline links, inline code text, hover text on nav links, card hover borders (at 40–50% opacity).
- **Deep Signal Blue** (`primary-container`): fill of primary buttons and the "Most Requested" badge. Text on it is **Ice White** (`on-primary-container`).
- **Electric Cyan** (`primary-fixed`): the hottest point on the page. The wordmark, price emphasis, primary-button hover fill (with **Abyss Teal** `on-primary-fixed` text), and the start of the hero headline gradient.

### Secondary / Tertiary (incidental)
- **Periwinkle Mist** (`secondary-fixed`) and **Soft Indigo** (`secondary`): appear on a handful of tags, the hero gradient's end stop, and hover on the Data Recovery links.
- **Status Teal** (`tertiary`): the pulsing status dot in the hero badge and a few assurance accents.

These are not roles. Do not spread them to new sections; reach for Console Sky instead.

### Neutral
- **Midnight Ink** (`background`): browser theme colour, deepest page tone.
- **Night Console** (`surface`): body background beneath the grid.
- **Void** (`surface-container-lowest`): navbar backing at 80% opacity with backdrop blur.
- **Panel Slate** (`surface-container`) and **Raised Slate** (`surface-container-high`): card fills, secondary buttons, tag and code-chip backgrounds.
- **Frost** (`on-surface`): headlines and strong text.
- **Fog** (`on-surface-variant`): body copy, descriptions, list text. Tailwind `slate-300`/`slate-400` are also used ad hoc for mid-emphasis text.
- **Wire** (`outline`) and **Hairline** (`outline-variant`): borders and dividers, almost always at 30–60% opacity.

### Named Rules
**The One Signal Rule.** Cyan is the only accent with a job. If an element needs attention, it gets Console Sky; if it needs the most attention on screen, Electric Cyan.

**The Translucent Border Rule.** Borders are never solid at full strength. Outlines sit at 30–60% opacity so panels read as edges of light, not boxes.

## Typography

**Display Font:** Space Grotesk (sans-serif fallback), weights 500–900
**Body Font:** Inter (sans-serif fallback), weights 400–700
**Icon Font:** Material Symbols Outlined

**Character:** Space Grotesk brings a slightly mechanical, engineered geometry to headings and labels; Inter keeps dense explanatory copy neutral and readable.

### Hierarchy
- **Display** (700, `clamp(2.5rem, 5vw + 1rem, 4rem)`, 1.1): the hero H1 only. The second line is a cyan-to-periwinkle gradient fill.
- **Headline** (600, `clamp(2rem, 3.5vw + 0.5rem, 2.5rem)`, 1.2): section H2s, always centred above a supporting paragraph.
- **Title** (700, ~1.125–1.25rem, 1.3): card and step H3s.
- **Body Large** (400, 18px, 1.6): hero and section lead paragraphs, max ~48rem.
- **Body** (400, 15px, 1.6; 12–14px in cards): descriptions and feature lists.
- **Label** (600–700, 10–13px, 0.06–0.1em tracking, uppercase): eyebrows, nav links, button text, tags, "Commercial Model" captions.
- **Numerals**: prices and step numbers (`01`–`04`) set in Space Grotesk at 1.5–1.875rem, weight 700–900.

### Named Rules
**The Uppercase Label Rule.** Every small piece of interface text (nav, buttons, eyebrows, tags) is uppercase Space Grotesk with wide tracking. Sentence case is reserved for reading text.

## Layout

A centred single column capped at 1280px (`container-max`) with 24px side gutters. Sections stack vertically with 80px vertical padding, some separated by a hairline top border at 30% opacity.

Every section follows the same frame: a centred header block (max 42–48rem) then a card grid. Grids are 1 column on mobile, 2 at `md` (768px), and 4 (pricing, workflow, hero badges) or 2 (service pillars) at `lg` (1024px). Grid gaps are 24px for compact cards and 32px for large pillar cards. The fixed navbar collapses its links below `lg`, leaving only the logo and the primary CTA; there is no mobile menu.

The hero is fully centred: badge, H1, two paragraphs, a CTA pair that stacks on mobile, then a row of four value badges separated by a top hairline.

## Elevation & Depth

Depth is mostly tonal and luminous rather than cast-shadow. Layers step up the slate scale (`surface` → `surface-container` → `surface-container-high`), panels are translucent with backdrop blur, and the "highest" elements glow rather than lift.

### Shadow Vocabulary
- **Cyan neon glow** (`box-shadow: 0 0 20px rgba(0,243,255,0.25), 0 0 40px rgba(56,189,248,0.1)`): the hero primary CTA only.
- **Navbar drop** (`shadow-lg` with black at 30%): separates the fixed bar from scrolling content.
- **Featured card halo** (`shadow-xl` with `primary` at 5%): the highlighted pricing card.
- **Ambient hero bloom**: a 700×500px `primary`/5% ellipse blurred 120px behind the hero.

### Named Rules
**The Glow-Not-Lift Rule.** Important things emit light; they do not float. Do not add hover lift (`translateY`) or heavy drop shadows.

## Shapes

Small, firm corners on actions; softer corners on containers.

- Buttons and tags: 4px.
- Icon tiles and hero value badges: 8px.
- Cards and panels: 12px; contact CTA panels: 16px.
- Status badges, the "Most Requested" ribbon, and the pulse dot: full pill/circle.
- Inline code chips: 4px with Raised Slate fill.

Glass panels carry a 1px Console Sky border at 14% with a brighter 30% top edge, which reads as light catching the top of a pane.

## Components

### Buttons
Compact, uppercase, and engineered; fills shift to Electric Cyan on hover.
- **Shape:** 4px corners.
- **Primary:** Deep Signal Blue fill, Ice White label text, 16px × 32px padding (10px × 20px in the navbar), trailing `arrow_forward` icon. The hero instance adds the cyan neon glow.
- **Hover:** fill becomes Electric Cyan with Abyss Teal text; `transition-all` at default duration.
- **Secondary:** Panel Slate fill, Wire border at 40%, Frost text; hover raises to Raised Slate and tints the border to Console Sky at 50%.
- **Card action:** full-width, Panel Slate fill with Electric Cyan text, flipping to the primary fill on hover.
- **Focus:** no custom focus style exists; browsers fall back to their default outline.

### Chips & Badges
- **Tag:** Raised Slate fill, 4px corners, uppercase label text in Console Sky (or Fog with a Hairline border for neutral tags).
- **Status pill:** Raised Slate at 80%, Wire border at 30%, Fog text, with a pulsing Status Teal dot.
- **Inline code chip:** Raised Slate fill, Console Sky monospace-sized text, for domains, aliases and TLDs inside copy.

### Cards / Containers
- **Glass pillar/pricing card:** translucent navy (70%) with 12px backdrop blur, 12px corners, 24–32px padding, Console Sky edge border, bottom-right circuit glow. Hover tints the border toward Console Sky (300ms colour transition). Content: icon tile + eyebrow + title, body, check-icon list, then a hairline-separated footer row ("Commercial Model" + price).
- **Step card:** Panel Slate at 40%, Hairline border at 40%, 12px corners, 24px padding. A large faded numeral (`01`) brightens to Console Sky on hover.
- **Value badge:** Panel Slate at 50%, Hairline border, 8px corners, 16px padding; Console Sky icon + uppercase label, then 12px Fog text.
- **Featured card:** stronger Console Sky border, faint halo, and a centred pill ribbon on the top edge.

### Navigation
Fixed top bar on Void at 80% with backdrop blur and a Hairline bottom border. Left: logo image plus an Electric Cyan "Pauli Tech" wordmark over a tiny uppercase "Systems Corp." Centre: uppercase, wide-tracked 12px Space Grotesk links in slate-300 that turn Console Sky on hover (the secondary Data Recovery link is dimmer). Right: compact primary button. Below 1024px the links are hidden.

### Section Header (signature)
Centred block: Console Sky Material icon + uppercase eyebrow, Headline-sized H2 in Frost, then a Fog lead paragraph. Every section opens this way.

## Do's and Don'ts

### Do:
- **Do** open new sections with the signature header (icon + uppercase eyebrow, H2, lead paragraph) while this system stands.
- **Do** use Console Sky for emphasis and icons, and save Electric Cyan for the single most important element in view.
- **Do** keep borders translucent (30–60% opacity) and cards on the slate container scale.
- **Do** use Material Symbols Outlined for icons, at the label size beside text.
- **Do** add a visible `:focus-visible` treatment to any new interactive element; the incumbent system lacks one.

### Don't:
- **Don't** introduce new uses of indigo or teal; they are incidental, not roles.
- **Don't** add photography, illustration or new decorative effects to this look without a redesign decision; it is a provisional snapshot.
- **Don't** use solid, full-strength borders or heavy drop shadows; depth is tonal and luminous.
- **Don't** add hover lift (`translateY`) to cards or buttons.
- **Don't** set reading text in uppercase or in Space Grotesk; that is for labels and headings only.
