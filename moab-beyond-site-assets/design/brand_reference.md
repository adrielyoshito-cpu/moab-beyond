# Moab & Beyond — Brand Reference

This is the definitive guide to Moab & Beyond's visual identity, voice, and aesthetic direction. Use this document when making any design or content decisions.

---

## Color Palette

All colors are defined as CSS custom properties. Use these exact hex values everywhere.

### Primary Colors

**--red: #C0392B**
- Primary brand color. Use for buttons, primary CTAs, highlights, tier badges, key data points.
- Very intentional use. Not for background fills unless paired with high opacity reduction.

**--red-dark: #922B21**
- Darker variant of primary red. Use for hover states on red buttons, dark backgrounds with red text.
- Links and text emphasis. Also used for "Expert" skill level indicators.

**--red-light: #E74C3C**
- Lighter variant. Use for softer highlights, secondary buttons, gentle emphasis.
- Email links, secondary CTAs. Also used for data viz highlights.

### Neutral / Grayscale

**--charcoal: #1C1C1E**
- Deep, warm dark gray. Use sparingly for text on very light backgrounds where pure black is too harsh.
- Sidebar backgrounds, very dark sections. Not for body text.

**--stone: #2C2C2E**
- Medium dark gray. Use for secondary text, disabled states, borders between light sections.
- Subtle separation between content areas.

**--sand: #F5F0E8**
- Warm, off-white. Primary light background color. Never pure white.
- Section backgrounds, card backgrounds, page background. Closest thing to a "white" in this palette.

**--sand-dark: #E8E0D0**
- Darker sand. Use for hover states on sand backgrounds, subtle borders, distinguishing cards.
- Dividers between sections. Grid lines in charts (low opacity).

**--black: #0D0D0D**
- True black, used very sparingly. Reserved for high-contrast text on bright backgrounds or very deep accents.
- Not body text. Use charcoal or stone instead.

**--white: #FFFFFF**
- Pure white. Use only for text on dark backgrounds, white strokes, or genuine white areas (clouds, sky, etc.).
- Avoid as page background (use sand instead).

### Text Colors

**--text-main: #1A1A1A**
- Default body text color. Slightly softer than pure black for readability and warmth.
- All paragraph text, labels, most content.

**--text-muted: #6B6B6B**
- Secondary/supporting text. Use for captions, helper text, less-important information.
- Chart labels, timestamps, placeholder text, breadcrumbs.

### Semantic Colors

**--success: #27AE60**
- Success states, confirmations, positive signals.
- Checkmarks, "Trip confirmed," success messages. Used sparingly.

**--warning: #F39C12**
- Warnings, caution, in-progress states.
- "Trip needs confirmation," cautionary messages. Used sparingly.

---

## Typography

All fonts are from **Google Fonts**. Load via `@import` in CSS or from Google Fonts API.

### Display / Headlines
**Font:** Playfair Display (serif, elegant)
**Weights:** 700 (bold), 900 (black)
**Usage:**
- Page headlines (H1)
- Section headers (H2)
- Large feature text
- Email subject lines (if stylized)
- Never use for body text or UI labels

**Loading:** `@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&display=swap');`

**Size guidelines:**
- H1 (page hero headline): 56px desktop, 32px mobile, line-height 1.2
- H2 (section header): 36px desktop, 28px mobile, line-height 1.3
- H3 (subsection): 24px desktop, 20px mobile, line-height 1.4

### Body / UI
**Font:** DM Sans (sans-serif, modern, geometric)
**Weights:** 400 (regular), 500 (medium), 600 (semibold)
**Usage:**
- All body text and paragraphs (400)
- Labels and buttons (500)
- Emphasized labels and smaller headlines (600)
- Form inputs, UI text

**Loading:** `@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&display=swap');`

**Size guidelines:**
- Body text: 16px desktop, 15px mobile, line-height 1.6
- Small text (captions): 13px, line-height 1.5
- Button/label text: 14px, line-height 1.5
- Large body (featured): 18px, line-height 1.7

### Data / Monospace
**Font:** DM Mono (monospace, data-focused)
**Weights:** 400 (regular)
**Usage:**
- Chart values and data labels
- Code or technical content (if needed)
- Statistics and numbers
- Data-heavy tables

**Loading:** `@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400&display=swap');`

**Size guidelines:**
- Chart values: 12px
- Large data display: 14px–16px
- Small data labels: 11px

### Font Pairing Example (CSS)
```css
:root {
  --font-display: 'Playfair Display', serif;
  --font-body: 'DM Sans', sans-serif;
  --font-data: 'DM Mono', monospace;
}

h1, h2, h3 {
  font-family: var(--font-display);
  font-weight: 700;
}

body, p, label, button {
  font-family: var(--font-body);
  font-weight: 400;
}

.chart-value, .data-label, [data-value] {
  font-family: var(--font-data);
}
```

---

## Logo & Logotype

### Logotype (Primary)
**Style:** Script logotype reading "Moab+ beyond"
**Styling:** Red cursive lettering, custom hand-drawn feel
**Color:** #C0392B (brand red) on light backgrounds, #FFFFFF on dark backgrounds
**Don't:**
- Never replace with a generic wordmark or icon
- Never simplify or redraw the letterforms
- Never convert to all-caps
- Never use in black, gray, or other colors

**Usage:**
- Header/navigation: 28–32px height (responsive)
- Email signature: 24px height
- Print/documents: 1–1.5 inches wide
- Don't shrink below 24px (legibility suffers)

### Icon (if needed)
If a simple icon is needed alongside the logotype, use a minimal rock/arch shape in brand red. This is secondary to the logotype and should never replace it.

---

## Aesthetic Direction

### Overall Feel
**Desert adventure. Rugged but beautiful. Red rock at golden hour. Warm, inviting, genuine.**

Think: Sunset on a canyon rim. A group of friends laughing around a fire. The particular red of Moab stone when the light hits it right. Not polished. Not corporate. Real.

### Color in Context

**Red:** Warmth, energy, adventure, the landscape itself. Not aggression. Use sparingly but boldly.

**Sand & Stone:** The actual landscape. Neutral base that lets the red shine. Comfortable and familiar to the community.

**Dark sections:** Use sparingly. When you do, add texture (see below) and pair with white/light text. Never black on black.

**White/Light:** Breathing room. Don't use pure white backgrounds — always sand.

### Texture & Grain

**Dark sections should have a subtle grain overlay** to add texture and visual warmth. This prevents them from feeling flat or corporate.

Implementation:
```css
background-color: #1C1C1E;
background-image:
  repeating-linear-gradient(
    45deg,
    transparent,
    transparent 2px,
    rgba(255, 255, 255, 0.03) 2px,
    rgba(255, 255, 255, 0.03) 4px
  );
```

**Optional:** Add very subtle noise texture to sand backgrounds for depth, but use restraint.

### Golden Hour Principle

When in doubt, ask: "Would this look good at golden hour?" Golden hour (sunset/sunrise) has warm, directional light. Colors are saturated but not blown out. Shadows are long and interesting.

Apply this to:
- Color choices: Warm tones preferred (reds, oranges, golds, warm grays)
- Photos: Prefer golden/sunset hour shoots
- Lighting in design: Warm, glowing highlights rather than cool whites
- Contrast: Strong but warm, not harsh

### Rugged but Beautiful

**Rugged elements:**
- Bold typography (Playfair Display 900 for emphasis)
- Hand-drawn logo (not clean/minimal)
- Grain textures
- Real community photos (not polished, not staged)
- Raw data visualizations (not overly decorated)

**Beautiful elements:**
- Thoughtful spacing and hierarchy
- High-quality photography
- Warm, intentional color choices
- Smooth animations and transitions
- Clear, readable typography
- Ample white (sand) space

**Balance:** The site should feel like it was made by people who spend time outside and know good design. Not a corporate adventure company. Not a minimalist design-for-design's-sake site.

---

## Brand Voice & Tone

### Core Principle
**Warm but direct. Adventure-forward. Like a friend talking to a friend he wants to bring outside.**

This applies to all copy — website, emails, social media, forms, error messages.

### Don'ts (What This Isn't)

**Never corporate:**
- No "We're thrilled to announce…"
- No "Maximize your outdoor experiences…"
- No "Leverage the power of community…"
- No jargon or corporate speak

**Never cheesy:**
- No "Adventure awaits!" (overused, hollow)
- No heart-eye emojis or exclamation point abuse
- No forced inspirational quotes
- No "Epic!" or "Awesome!" used unironically

**Never generic travel-brand language:**
- No "Discover the beauty of…"
- No "Immerse yourself in nature…"
- No "Create unforgettable memories…"
- No stock photography captions

### What It Should Feel Like

**Direct:** Say what you mean. No fluff. "You vote on what you want" not "Democratically determine your adventure preferences."

**Specific:** Use real details. "Perseids meteor shower at Goblin Valley on August 12–13" not "Stargazing opportunities."

**Warm:** Like you're talking to someone you like. Casual, genuine, human. Use contractions. Use "you" a lot.

**Adventure-forward:** Lead with the activity and the feeling, not the logistics. "Let's go diving" not "Scuba trips available."

**Honest:** No false claims. "33 trips on the table" (real number) not "Hundreds of trips planned."

### Writing Examples

**✓ Good:**
"You flagged [Trip Name] as something you'd want to do. It's moving forward."
"Six years and 100+ events later, it's become something more."
"Click any trip to learn more or raise your hand."

**✗ Bad:**
"Your survey response has been prioritized for matching."
"Join our thriving adventure ecosystem."
"Expedite your outdoor journey discovery process."

### Tone Variations by Context

**Homepage / Marketing:** Warm, inviting, excited but not hyped. Make people want to join.
*"Your next adventure is waiting."*

**Demand page / Data:** Direct, honest, a little nerdy. Show the data and let it speak.
*"Real survey data from 109 members. Two separate surveys, kept honest."*

**Emails:** Conversational, brief, like a message from a friend. Sign with Adriel's name.
*"You just signed up for the Moab & Beyond adventure intel — glad you're here."*

**Error messages / Forms:** Helpful, unpretentious. Be honest about what went wrong.
*"That email isn't in our system yet. Sign up at the top of the page first."*

**Forms / CTAs:** Clear and action-oriented. No sales speak.
*"Send this to Adriel" (not "Submit Your Interest Inquiry")*

---

## Design System Principles

### Spacing
Use a base unit of 8px. All spacing should be multiples of 8px (8, 16, 24, 32, 40, 48, 56, 64, etc.).

**Standard gaps:**
- Padding inside cards/sections: 24px–32px
- Gap between sections: 40px–60px
- Margin below headlines: 16px–24px
- Padding around text blocks: 20px minimum

### Borders & Shadows
**Borders:** Use sparingly. Prefer light sand (#E8E0D0) at 1px. 0.5px for very subtle dividers.

**Shadows:** Subtle, warm-tinted. Example:
```css
box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
```

Avoid harsh or dark shadows. Think "soft morning light" not "overhead fluorescent."

### Border Radius
**Slight rounding only.** Use 4px–8px for most elements (buttons, cards, inputs). Avoid rounded corners that look soft or bubbly.

### Interactive States
**Button hover:** Darken by ~10%, never lose legibility.
```css
button:hover {
  background-color: darken(original, 10%);
}
```

**Link hover:** Underline and slightly change color (darken), never disappear the text.

**Focus states:** Always visible. Use a 2px solid outline in brand red (#C0392B), 2px offset from element.

**Disabled states:** Reduce opacity to 0.5, don't change color (preserve ability to recognize the element).

### Animations
**Philosophy:** Smooth, purposeful, not distracting. Animations support understanding, not replace it.

**Timing:**
- Micro-interactions (button press, hover): 200ms
- Page transitions: 300ms
- Scroll-triggered animations: 600ms–800ms
- Avoid anything slower than 1 second (feels unresponsive)

**Easing:** Prefer `ease-out` and `cubic-bezier(0.25, 0.46, 0.45, 0.94)` for natural feel.

**Rule:** If animation doesn't clarify or delight, remove it. No animation for animation's sake.

---

## Photography Style

### Tone & Aesthetic
- **Golden hour preferred** — warm, directional light
- **Real community photos** — actual people doing things, not posed/staged (unless it's a group shot)
- **Action-oriented** — climbing, jumping, gathering, not standing and smiling at camera
- **Saturated but true colors** — reds, oranges, blues pop but don't look oversaturated
- **Clear composition** — one focal point, no busy backgrounds behind text

### What Works
- Groups of people in real moments
- Landscape/action shots with people for scale
- Sunset/sunrise light
- Red rock and desert scenery
- Water/scuba activities (blues and clear water)
- Nighttime/stars (deep, clear skies)

### What Doesn't Work
- Overposed group photos (everyone looking at camera, forced smiles)
- Stock photos (too generic, wrong vibe)
- Overly filtered or HDR'd images
- Harsh midday light (flat, washed out)
- Cluttered backgrounds behind subjects
- Logos or watermarks visible

---

## Responsive Breakpoints

Use these breakpoints for responsive design:

```css
/* Mobile first */
/* Up to 640px: Mobile */
/* 640px–1024px: Tablet */
/* 1024px+: Desktop */

@media (min-width: 640px) { /* Tablet */ }
@media (min-width: 1024px) { /* Desktop */ }
```

**Key adjustments:**
- Font sizes: Reduce 10–15% on mobile
- Spacing: Reduce by ~25% on mobile
- Hero height: 400px mobile, 500–600px tablet, 600–800px desktop
- Grid columns: 1 mobile, 2 tablet, 3+ desktop

---

## Accessibility Standards

### Color Contrast
- Text on backgrounds: Minimum WCAG AA (4.5:1 for normal text, 3:1 for large text)
- Test with: WebAIM Contrast Checker
- Red (#C0392B) on sand (#F5F0E8): 4.6:1 ✓ Passes AA
- Charcoal (#1C1C1E) on sand: 8.5:1 ✓ Passes AAA

### Typography
- Minimum font size: 13px (12px only for labels/data)
- Line height: 1.5–1.7 for body text (readability)
- Line length: 50–75 characters (optimal reading width)

### Interactive Elements
- Minimum touch target: 44px × 44px (buttons, links on mobile)
- Always show focus state (outline or highlight)
- Labels on all form inputs
- Error messages associated with inputs (aria-describedby)

### Images
- All images need alt text
- Decorative images: alt="" (empty)
- Meaningful images: Describe what's in it and why it matters
- Example: alt="Group of 8 people sitting on red rock with large natural arch in background"

---

## Quick Reference Cheat Sheet

| Element | Color | Font | Size | Notes |
|---------|-------|------|------|-------|
| Page H1 | --text-main | Playfair 700 | 56px (36px mobile) | Bold, inviting |
| Section H2 | --text-main | Playfair 700 | 36px (24px mobile) | Strong presence |
| Body text | --text-main | DM Sans 400 | 16px | Warm gray, readable |
| Secondary text | --text-muted | DM Sans 400 | 14px–15px | Captions, supporting |
| Primary button | --white | DM Sans 600 | 14px | BG: --red, hover: --red-dark |
| Secondary button | --red | DM Sans 600 | 14px | BG: --sand, border: --red |
| Links | --red-dark | DM Sans 400 | Inherit | Underline on hover |
| Chart values | --text-muted | DM Mono 400 | 12px | Data labels |
| Card background | -- white/sand | N/A | N/A | Use --sand, not white |
| Section BG | --sand | N/A | N/A | Warm off-white |
| Dark section BG | --charcoal | N/A | N/A | Add grain texture |
| Borders | --sand-dark | N/A | 1px | Light dividers only |
| Success message | --success (#27AE60) | DM Sans 500 | 14px | Confirmations |
| Warning message | --warning (#F39C12) | DM Sans 500 | 14px | Caution states |

---

## Design Approval Checklist

Before shipping any design:

- [ ] Brand colors used correctly (red for primary, sand for backgrounds)
- [ ] Typography follows guidelines (Playfair for headlines, DM Sans for body)
- [ ] Photography is high-quality and golden-hour/adventure-forward
- [ ] Voice is warm but direct, no corporate/cheesy/generic language
- [ ] Spacing consistent (multiples of 8px)
- [ ] Mobile breakpoint included and looks good
- [ ] Contrast passes WCAG AA
- [ ] Focus states visible for all interactive elements
- [ ] Animations smooth and purposeful (600–800ms, ease-out)
- [ ] Logo used (never replaced), red or white, minimum 24px
- [ ] No stock photos (real community photos only)
- [ ] Copy reads like a friend, not a company
- [ ] Dark sections have grain texture
- [ ] All images have alt text
- [ ] Site feels rugged but beautiful, warm, genuine

---

## Support & Questions

This brand reference is the source of truth. When in doubt, refer back to these principles. If something isn't covered here, ask Adriel — consistency across the project matters.
