# Design System Master File — HELM Marine Management

> **LOGIC:** When building a specific page, first check `pages/[page-name].md` in this folder.
> If that file exists, its rules **override** this Master file.
> If not, strictly follow the rules below.

---

**Project:** HELM Marine Management
**Tagline:** The luxury of effortless ownership.
**Category:** Luxury hospitality / private concierge (marine)
**Generated:** 2026-12-09 with UI/UX Pro Max, then configured to the HELM brand brief
**Design Dials:** Variance 3/10 (Centered / Minimal) | Motion 3/10 (Subtle) | Density 3/10 (Spacious)

**Positioning in one line:** A luxury hospitality company that happens to manage boats. The site should feel like private aviation or a fine hotel, not a marine service shop.

---

## Global Rules

### Color Palette

Brand colors are fixed by the HELM brief. Contrast ratios were measured (WCAG 2.x).

| Role | Hex | CSS Variable | Notes |
|------|-----|--------------|-------|
| Primary (Midnight Navy) | `#142B39` | `--color-primary` | Headlines, dark sections, primary buttons |
| On Primary | `#F4F0E7` | `--color-on-primary` | Ivory on navy = 12.87:1 |
| Background (Warm Ivory) | `#F4F0E7` | `--color-background` | Default page background |
| Foreground (Charcoal) | `#353B3E` | `--color-foreground` | Body text. 10.0:1 on ivory |
| Accent (Champagne) | `#B9A384` | `--color-accent` | **Decorative only on light backgrounds** (rules, hairlines, icons ≥24px, numerals). 2.14:1 on ivory — never for text there |
| Accent Text (Deep Champagne) | `#7A6748` | `--color-accent-text` | Eyebrows/labels on ivory. 4.78:1 |
| Accent on Dark | `#B9A384` | `--color-accent-on-dark` | Champagne text on navy is fine: 6.02:1 |
| Card | `#FBF9F4` | `--color-card` | Slightly lighter than ivory |
| Muted | `#EAE4D8` | `--color-muted` | Section bands, table stripes |
| Muted Foreground | `#5E6569` | `--color-muted-foreground` | Secondary text. 5.21:1 on ivory |
| Border | `#D9D0BF` | `--color-border` | Hairlines, 1px only |
| Destructive | `#9B2C2C` | `--color-destructive` | Form errors, "Immediate attention required" |
| Ring | `#142B39` | `--color-ring` | Focus ring, 2px offset 2px |

**Report status colors** (digital service reports, portal): Good `#3F6B4F` · Attention recommended `#8A6420` · Immediate attention `#9B2C2C`. Always pair with a text label; never color alone.

**Forbidden:** bright/saturated blues, nautical primaries (red/white/blue), gradients, pure black `#000`, pure white page backgrounds.

```css
:root {
  --color-primary: #142B39;
  --color-on-primary: #F4F0E7;
  --color-background: #F4F0E7;
  --color-foreground: #353B3E;
  --color-accent: #B9A384;
  --color-accent-text: #7A6748;
  --color-card: #FBF9F4;
  --color-muted: #EAE4D8;
  --color-muted-foreground: #5E6569;
  --color-border: #D9D0BF;
  --color-destructive: #9B2C2C;
  --color-ring: #142B39;
}
```

### Typography

- **Heading Font:** Cormorant Garamond (500–600). Refined serif for the wordmark, headlines and pull quotes.
- **Body / UI Font:** Jost (300–500). Clean geometric sans for body, nav, buttons and labels.
- **Wordmark lockup:** `HELM` in Cormorant Garamond 600, letter-spacing 0.08em; `MARINE MANAGEMENT` beneath in Jost 400, uppercase, ~22% of the HELM cap height, letter-spacing 0.32em.
- **Eyebrows/labels:** Jost 500, uppercase, 12–13px, letter-spacing 0.2em, color `--color-accent-text` (or champagne on navy).
- **Scale:** H1 56–72px desktop / 40px mobile, line-height 1.05 · H2 40–48px · H3 26–28px · Body 17–18px, line-height 1.65 · Max line length 65ch.
- Headlines in sentence case. No all-caps serif headlines; caps belong to small sans labels.

```css
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Jost:wght@300;400;500&display=swap');
```

### Spacing Variables

*Density: 3/10 — Spacious. White space is part of the luxury signal.*

| Token | Value | Usage |
|-------|-------|-------|
| `--space-xs` | `4px` | Tight gaps |
| `--space-sm` | `8px` | Icon gaps, inline spacing |
| `--space-md` | `24px` | Standard padding |
| `--space-lg` | `40px` | Card padding |
| `--space-xl` | `64px` | Large gaps |
| `--space-2xl` | `96px` | Section padding (mobile: 64px) |
| `--space-3xl` | `144px` | Hero padding (mobile: 96px) |

### Shape & Depth

- Border radius: **2px** for buttons, inputs and cards (near-square reads as tailored). Never pill buttons.
- Prefer 1px `--color-border` hairlines over shadows.
- One shadow only, for overlays: `0 12px 32px rgba(20, 43, 57, 0.12)`.

---

## Component Specs

### Buttons

```css
.btn-primary {               /* "Request a Private Consultation" */
  background: var(--color-primary);
  color: var(--color-on-primary);
  font: 500 14px/1 'Jost', sans-serif;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  padding: 18px 32px;
  border: 1px solid var(--color-primary);
  border-radius: 2px;
  transition: background-color 250ms ease, color 250ms ease;
  cursor: pointer;
}
.btn-primary:hover { background: #0E202B; }

.btn-secondary {             /* text-weight alternative */
  background: transparent;
  color: var(--color-primary);
  border: 1px solid var(--color-primary);
  /* same type & padding as primary */
}
.btn-secondary:hover { background: var(--color-primary); color: var(--color-on-primary); }

/* On navy sections: ivory fill + navy text, or ivory outline. */
:focus-visible { outline: 2px solid var(--color-ring); outline-offset: 3px; }
```

Button copy: invitations, not sales. "Request a Private Consultation", "Explore Memberships", "Speak with HELM". Never "Get a Free Quote", "Buy Now", "Sign Up".

### Cards (membership tiers, services)

```css
.card {
  background: var(--color-card);
  border: 1px solid var(--color-border);
  border-radius: 2px;
  padding: var(--space-lg);
  transition: border-color 250ms ease;
}
.card:hover { border-color: var(--color-accent); }
.card--featured {            /* Signature tier */
  background: var(--color-primary);
  color: var(--color-on-primary);
  border-color: var(--color-primary);
}
```

No lift/translate on hover. Featured tier is distinguished by the navy fill and a small champagne "Most chosen" label, not by size.

### Inputs

```css
.input {
  background: transparent;
  border: 0;
  border-bottom: 1px solid var(--color-border);
  border-radius: 0;
  padding: 14px 0;
  font: 400 17px 'Jost', sans-serif;
  color: var(--color-foreground);
  transition: border-color 200ms ease;
}
.input:focus { border-bottom-color: var(--color-primary); outline: none; box-shadow: 0 1px 0 var(--color-primary); }
```

Visible labels above every field (Jost 500 uppercase 12px). Consultation form fields: name, email, phone, neighborhood, vessel make/length, preferred contact time. Nothing more.

### Modals

```css
.modal-overlay { background: rgba(20, 43, 57, 0.55); }
.modal { background: var(--color-background); border-radius: 2px; padding: 48px; max-width: 520px; width: 90%; box-shadow: 0 12px 32px rgba(20,43,57,.12); }
```

---

## Style Guidelines

**Style:** Quiet luxury — minimal, editorial, hospitality-grade.

**Keywords:** Understated, timeless, spacious, tailored, warm neutrals, serif-led, photography-forward.

**Reference feel:** private aviation and fine hotel websites (calm, confident, few words).

**Imagery:** Professional photography only — center consoles at private docks, waterfront estates at golden hour, clean helms and details, uniformed staff at work. Warm grade, natural light. Full-bleed hero image with a navy overlay (35–45%) to keep ivory text ≥4.5:1.

**Iconography:** Thin-line SVG (1.25–1.5px stroke, Lucide-style) in navy or champagne. No anchors, fish, ships' wheels, cartoon boats or emoji.

**Voice:** Calm, precise, second person. Short sentences. Promise peace of mind and time back, never guarantees about storm outcomes or mechanical condition.

### Page Pattern (marketing site)

- **Conversion strategy:** Consultative. One primary CTA ("Request a Private Consultation") repeated in the header, after memberships and at the close.
- **Section order:** Hero > The promise (3 outcomes) > How it works (consultation → vessel profile → ongoing care) > Memberships (Essential / Signature / Reserve) > Service reports preview > Hurricane preparedness > Service areas > Closing CTA.
- **Social proof:** Add testimonials only once real members provide them (with permission). Until then use founder story and the sample service report as proof.

---

## Motion

Subtle scroll reveal only: opacity 0→1, y 12px→0, 350ms, ease-out. Respect `prefers-reduced-motion` (render final state). No parallax, no autoplay carousels, no counters.

---

## Anti-Patterns (Do NOT Use)

- ❌ Generic marine branding: anchors, ship wheels, rope borders, waves, bright blues
- ❌ Discount language, "free quote", urgency timers, pop-ups on load
- ❌ Stock photos that look staged or low-quality
- ❌ Champagne `#B9A384` as text on ivory/light backgrounds (fails contrast)
- ❌ Pill buttons, heavy shadows, gradients, glassmorphism
- ❌ Invented testimonials, reviews or member counts
- ❌ Emojis as icons
- ❌ Invisible focus states; layout-shifting hovers

---

## Pre-Delivery Checklist

- [ ] Only HELM palette tokens used; no raw off-brand hex
- [ ] All text ≥4.5:1 (champagne text only on navy)
- [ ] Cormorant Garamond for headings, Jost for everything else
- [ ] Primary CTA reads "Request a Private Consultation"
- [ ] No anchors/fish/wheels/bright blue
- [ ] SVG icons, consistent stroke
- [ ] `cursor: pointer` and 200–250ms transitions on interactive elements
- [ ] Focus states visible
- [ ] `prefers-reduced-motion` respected
- [ ] Responsive at 375, 768, 1024, 1440px; no horizontal scroll
