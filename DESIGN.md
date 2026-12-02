---
name: Pauli Technology Corp.
description: An engineering-led technology corporation whose headquarters is Saskatoon's own riverfront skyline at dusk.
colors:
  ink: "#0a0d13"
  night: "#0f131c"
  dusk: "#161c29"
  slate: "#262d3d"
  rule: "#2f3748"
  paper: "#ede7dc"
  mist: "#aaa69d"
  amber: "#ffb45c"
  amber-lit: "#ffc983"
  neon: "#ff3b4e"
typography:
  display:
    fontFamily: "Michroma, Hanken Grotesk, sans-serif"
    fontSize: "2.75rem"
    fontWeight: 400
    lineHeight: 1.12
    letterSpacing: "0.04em"
  headline:
    fontFamily: "Michroma, Hanken Grotesk, sans-serif"
    fontSize: "1.9rem"
    fontWeight: 400
    lineHeight: 1.25
    letterSpacing: "0.04em"
  statement:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "2rem"
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: "-0.015em"
  title:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 600
    lineHeight: 1.375
  body:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Michroma, Hanken Grotesk, sans-serif"
    fontSize: "0.85rem"
    fontWeight: 400
    lineHeight: 1.25
    letterSpacing: "0.04em"
  meta:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "0.95rem"
    fontWeight: 400
    lineHeight: 1.625
  display-tablet:
    fontFamily: "Michroma, Hanken Grotesk, sans-serif"
    fontSize: "2.4rem"
    fontWeight: 400
    lineHeight: 1.12
    letterSpacing: "0.04em"
  headline-mobile:
    fontFamily: "Michroma, Hanken Grotesk, sans-serif"
    fontSize: "1.5rem"
    fontWeight: 400
    lineHeight: 1.25
    letterSpacing: "0.04em"
  headline-contact:
    fontFamily: "Michroma, Hanken Grotesk, sans-serif"
    fontSize: "2.1rem"
    fontWeight: 400
    lineHeight: 1.3
    letterSpacing: "0.04em"
  statement-mobile:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "1.6rem"
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: "-0.015em"
  price:
    fontFamily: "Hanken Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "1.65rem"
    fontWeight: 600
    lineHeight: 1.25
  wordmark:
    fontFamily: "Michroma, Hanken Grotesk, sans-serif"
    fontSize: "0.9rem"
    fontWeight: 400
    lineHeight: 1.25
    letterSpacing: "0.04em"
  numeral:
    fontFamily: "Michroma, Hanken Grotesk, sans-serif"
    fontSize: "0.75rem"
    fontWeight: 400
    lineHeight: 1
    letterSpacing: "0.04em"
rounded:
  hairline: "2px"
spacing:
  gutter-mobile: "20px"
  gutter: "32px"
  container: "1240px"
  section: "96px"
  section-lg: "128px"
  row: "28px"
components:
  button-primary:
    backgroundColor: "{colors.amber}"
    textColor: "{colors.ink}"
    rounded: "{rounded.hairline}"
    padding: "15.2px 24px"
  button-primary-hover:
    backgroundColor: "{colors.amber-lit}"
    textColor: "{colors.ink}"
  button-primary-compact:
    backgroundColor: "{colors.amber}"
    textColor: "{colors.ink}"
    rounded: "{rounded.hairline}"
    padding: "10px 16px"
  button-utility:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    padding: "8px 12px"
  link-quiet:
    textColor: "{colors.paper}"
  link-quiet-hover:
    textColor: "{colors.amber}"
  nav-bar:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.mist}"
    height: "72px"
---

# Design System: Pauli Technology Corp.

## Overview

**Creative North Star: "The Headquarters at Dusk"**

A local megacorp at dusk. The mood is professional cyberpunk, a retro-future corporation, translated into something real: the Saskatoon River Landing skyline and its truss bridge over the South Saskatchewan River, drawn as an authored SVG at the moment the office windows come on. The corporation leads. Its name is set in wide Michroma capitals; everything a person actually reads is set in a plain grotesk, Hanken Grotesk, so the voice is corporate and the reading is easy.

The site stays dark. Surfaces are flat planes of river-ink and dusk-slate, separated by hairline rules rather than boxes. Amber is light, and only light: lit windows, the horizon glow, reflections on the river, and the one primary action. Thin neon-red verticals on the glass tower are the rare second accent and live only inside the skyline. Density is calm: long ledgers of rows, generous section padding, prices and terms stated plainly.

The world carries no film branding (no names, emblems or slogans from any film) and no third-party logos. There is no glass, no blur, no glow halo and no card used as structure.

**Key Characteristics:**
- Dark, flat, hairline-ruled planes stepping between ink, night and dusk.
- Michroma capitals for the corporate voice; Hanken Grotesk for every sentence.
- Amber as light and as the single primary action; neon red only inside the skyline.
- Ledgers (rows between rules) instead of cards.
- One authored motion moment: the skyline windows light once on load.

## Colors

A night-time city palette: blue-black ground, warm paper text, amber light, one rare red.

### Primary
- **Window Amber** (#ffb45c): the colour of lit windows, the horizon haze, deck lamps and river reflections in the skyline; the fill of the primary "Email us" button; text selection; the focus ring; the hover colour of quiet links. Nothing else.
- **Lit Amber** (#ffc983): the primary button's hover state only.

### Secondary
- **Tower Neon** (#ff3b4e): thin vertical light strips on the glass tower, three aircraft-warning dots, and their broken reflections in the river. Skyline only; never on interface chrome or text.

### Neutral
- **River Ink** (#0a0d13): page ground, nav bar, footer, and the Capabilities and Pricing bands. Also the theme colour.
- **Night** (#0f131c): alternate band ground (principles strip, About, Help for individuals) one step above ink.
- **Dusk Slate** (#161c29): the brightest band ground (How we work); the step-node fill.
- **Slate** (#262d3d): scrollbar thumb.
- **Hairline** (#2f3748): every rule, border and divider: section tops, ledger rows, nav underline, step track, utility-button stroke.
- **Paper** (#ede7dc): headings and primary text; body copy runs at 85–90% opacity of paper.
- **Mist** (#aaa69d): secondary text: examples, terms, captions, nav links at rest, meta lines, check icons.

### Named Rules
**The Amber Is Light Rule.** Amber appears only as light (windows, horizon, reflections, lamps) and as the single primary action, plus the focus ring and quiet-link hover that point at actions. Never as decoration, a heading colour, a border or a background band.

**The Neon Stays In The City Rule.** Tower Neon is a skyline material. It never appears on buttons, text, rules or icons outside the illustration.

**The Stay Dark Rule.** Every band is one of ink, night or dusk. There is no light section.

## Typography

**Display Font:** Michroma (with Hanken Grotesk, sans-serif), self-hosted woff2
**Body Font:** Hanken Grotesk (with ui-sans-serif, system-ui, sans-serif), self-hosted variable 400–700

**Character:** Michroma is extremely wide retro-future capitals: the corporation's nameplate voice. Hanken Grotesk is a plain, warm grotesk that carries every sentence, figure and price.

### Hierarchy
- **Display** (Michroma 400, 1.9rem → 2.4rem → 2.75rem, 1.12, uppercase, 0.04em): the wordmark block "Pauli / Technology / Corp." in the hero, one word per line.
- **Headline** (Michroma 400, 1.5rem → 1.9rem, 1.25, uppercase, 0.04em): section headings (What we do, How we work, Pricing, the About heading, the contact line at up to 2.1rem).
- **Statement** (Hanken Grotesk 600, 1.6rem → 2rem, 1.15, −0.015em): the hero promise sentence. Prices use the same face at 600, 1.65rem, tabular figures.
- **Title** (Hanken Grotesk 600, 1.125–1.25rem, ~1.375): ledger row names, workflow step titles, definition terms.
- **Body** (Hanken Grotesk 400, 1.0625rem, 1.6): reading text; lead paragraphs step up to 1.125–1.25rem with relaxed leading. Measures stay between ~26rem and ~38rem.
- **Label** (Michroma 400, 0.85–1.05rem, uppercase, 0.04em): short corporate names that are themselves content: offer names in the pricing ledger, principle terms, the nav and footer wordmark.
- **Meta** (Hanken Grotesk 400, 0.95rem, mist): terms, examples, captions, nav links, footnotes.

### Named Rules
**The Two Voices Rule.** Michroma is for the corporation's names (wordmark, section headings, offer and principle names). Anything a reader must parse as a sentence is Hanken Grotesk. Michroma tracking stays at 0.04em; it is already wide.

**The Heading Stands Alone Rule.** No eyebrow or kicker label sits above a heading. A heading opens its section directly.

## Layout

A single centred container (1240px max) with 20px side gutters on mobile and 32px from 640px. Sections are full-bleed bands, each opened by a 1px hairline at the top, with 96px vertical padding (128px at 1024px and up).

The recurring desktop grid is an asymmetric 5:7 split: the heading and lead paragraph on the left (often sticky at 112px from the top), the ledger or detail on the right, with an 80px column gap. Pricing rows use three columns (13rem name, flexible detail, 15rem right-aligned price). How we work is a four-step horizontal track (two columns at tablet, one on mobile). Everything collapses to a single column on mobile; the nav collapses to a Menu disclosure below 1024px.

The hero fills the viewport (100svh). Copy sits upper left over the sky; the skyline SVG is anchored to the bottom edge, full width on desktop and widened to 230vw and shifted on mobile so the glass tower stays in frame. The fixed 72px nav bar sets an 88px scroll offset for anchor links.

**The Ledger Rule.** Lists of things (capabilities, offers, prices, individual services) are rows between hairlines, never a grid of boxes.

## Elevation & Depth

Flat. There are no shadows anywhere in the interface. Depth comes from tonal steps between bands (ink → night → dusk) and from the skyline itself, where depth is drawn: haze, layered tower silhouettes, darker foreground truss, river gradient.

### Named Rules
**The Flat Planes Rule.** No box-shadow, no glow halo, no glass, no backdrop blur. If something needs separation, use a hairline or a tonal band step.

## Shapes

Square. The only radius is a 2px softening on the primary button and the focus ring; ledgers, images, the nav and the utility button have square corners. The one round form is the workflow step node (a 28px circle with a 2px paper stroke) riding a 2px hairline track. Icons are 1.75px stroke, square caps, mitred joins, drawn inline and decorative (aria-hidden). The founder portrait is a square-cornered 4:5 crop.

## Components

### Buttons
Solid, plain and warm: the lit window you are invited to knock on.
- **Shape:** barely softened corners (2px).
- **Primary:** Window Amber fill, River Ink text, Hanken Grotesk 700, 15.2px × 24px padding, an optional trailing arrow or leading mail icon with 9.6px gap. One per view: hero, contact, nav.
- **Hover / Focus:** fill lifts to Lit Amber over 160ms ease-out; focus is the global 2px amber outline at 3px offset.
- **Compact:** the nav instance runs at 10px × 16px.
- **Utility:** the "Copy address" control: transparent on ink, 1px hairline border, paper text and copy icon, square; border brightens toward paper on hover. Confirms with "Copied" and an aria-live message.

### Quiet Links
- **Style:** paper text with a 1px underline at 35% paper, 0.2em offset, often with a small trailing arrow.
- **Hover:** text and underline turn amber (160ms). Used for every secondary action (per-offer emails, footer links, data recovery).

### Ledger Rows
- **Structure:** a list opened by a hairline top border; each row closes with a hairline bottom border and 28–36px vertical padding.
- **Content:** a title (Hanken 600, or Michroma label for priced offers), paper detail, mist secondary line; prices right-aligned, Hanken 600 with tabular figures, mist terms beneath.
- **No background, no radius, no shadow.**

### Navigation
- **Style:** fixed 72px River Ink bar with a hairline bottom border. Michroma wordmark left; Hanken 0.95rem mist links that turn paper on hover; compact amber "Email us" at the end.
- **Mobile:** a native disclosure ("Menu" with a three-line icon) opens a full-width ink panel of hairline-divided links and a full-width amber button. Links and Escape close it.

### Workflow Track
Four numbered steps along a 2px hairline track. Each step's number sits in a 28px dusk circle with a 2px paper ring, Michroma 0.75rem numerals, straddling the track; title and body sit below.

### Skyline at Dusk (signature)
The authored, seeded SVG of the Saskatoon riverfront: haze gradient to an amber horizon, stepped tower silhouettes with window grids in four warm tones, neon verticals on the glass tower, a four-span camelback truss bridge in near-black across the foreground, amber deck lamps and broken ripple reflections in the river. It is the only illustration and the only place the city's light lives. Its one motion: lit panes rise from 30% to 95% opacity once on load, 1100ms with cubic-bezier(0.16, 1, 0.3, 1), staggered 0–1400ms; under reduced motion they render lit instantly.

## Do's and Don'ts

### Do:
- **Do** keep every band on ink, night or dusk, separated by 1px Hairline (#2f3748) tops.
- **Do** set the corporation's names and section headings in Michroma capitals at 0.04em tracking, and every sentence in Hanken Grotesk.
- **Do** present lists as ledgers: rows between hairlines, prices right-aligned with tabular figures.
- **Do** reserve Window Amber for light in the skyline and for the single primary action, its focus ring and quiet-link hover.
- **Do** limit motion to colour and underline transitions (160ms ease-out) outside the skyline's one load moment, and make that moment instant under reduced motion.
- **Do** draw icons inline at 1.75px stroke with square caps, aria-hidden.

### Don't:
- **Don't** use glass panels, backdrop blur, glow halos or box-shadows.
- **Don't** use cards as structure; no boxed grids of features or prices.
- **Don't** place eyebrow or kicker labels above headings.
- **Don't** use amber or neon as decoration, heading colour, borders or background bands; neon never leaves the skyline.
- **Don't** add a light-mode section or a light band.
- **Don't** use film branding (names, emblems, slogans) or third-party logos.
- **Don't** add a second authored motion moment, scroll-triggered reveals or looping animation.
