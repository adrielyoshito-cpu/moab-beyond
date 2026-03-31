# Moab & Beyond Developer Handoff

Welcome to the Moab & Beyond website project. This is the complete asset and specification package for building and launching the site.

---

## What's In This Package

This folder contains everything you need to build the Moab & Beyond site. Organized into three main sections:

### `/data`
Four JSON files containing all trip demand data, community profile data, and historical surveys.

**Files:**

1. **community_profile.json**
   - Community demographics and activity breakdown
   - Fields: `activities` (array of activities with participation %), `experience_levels` (skill distribution), `top_skills` (what people offer), `member_count`, `founding_date`
   - Use for: Community profile chart, "Who's in this" section, radar/icon grid visualization

2. **february_survey_data.json**
   - 75 respondent survey from February 2026
   - Fields per response: `trip_name`, `trip_type`, `region`, `difficulty`, `duration`, `respondent_interest` (1–5 scale), `respondent_very_interested` (boolean), `respondent_notes` (optional)
   - Use for: Trip demand board (all 33 trips), intensity vs. reach scatter plot, aggregate statistics

3. **march_survey_data.json**
   - 34 respondent survey from March 2026 (KEPT SEPARATE from February)
   - Same structure as February data, with 25 trips/events
   - Use for: Trip demand board (separate tab or section), year-over-year comparison
   - Important: Do not mix with February data in charts (keep surveys visually distinct)

4. **trips_archive.json**
   - Historical trips from 2021–2026 with average scores
   - Fields per trip: `trip_name`, `trip_type`, `year_proposed`, `avg_score` (0–5), `hosted` (boolean)
   - Use for: "Then vs. Now" comparison chart (show 2021 avg vs. 2026 demand pattern)

All data is read-only. Updates come through Supabase (see below).

### `/content`
Three markdown files with all website copy, email templates, and admin guidance.

**Files:**

1. **website_copy.md**
   - Complete website copy for all pages/sections
   - Sections: Homepage, Trip Demand page, Charts section, What's Happening page, About/Values
   - Includes: Headlines, subheadlines, CTAs, form labels, modals, success messages, footer
   - Use as: Direct copy for the site (no rewriting needed)
   - Voice: Warm but direct, adventure-forward, like a friend

2. **email_templates.md**
   - Three email templates: Welcome, Trip Launch, Monthly Intel
   - All copy is ready to use — fill in [bracketed placeholders] with dynamic data
   - Use for: Transactional and marketing emails
   - Note: All emails are plain text, signed by Adriel

3. **admin_guide.md**
   - Instructions for Adriel on maintaining the site post-launch
   - Covers: Update cadence, how to add trips/events, how to review host submissions, how to export email list, monthly email checklist
   - Includes: What Adriel can do in Supabase vs. what needs a developer
   - Use for: Training, reference during development (so you know what Adriel needs to do himself)

### `/design`
Three specification documents for visual design, charts, and photo usage.

**Files:**

1. **chart_specs.md**
   - Exact technical specifications for all 5 charts on the demand insights page
   - Charts: Category Demand (bar), Intensity vs. Reach (scatter), Then vs. Now (grouped bars), Community Profile (radar/icon grid), Experience Level (donut)
   - For each: dimensions, colors, typography, animation, interactivity, data structure, quadrant labels, etc.
   - Use for: Building charts (following specs ensures visual consistency)

2. **photo_manifest.md**
   - Catalog of all available community photos with recommended usage
   - Organized by category: Hero candidates, section backgrounds, community/social, activity-specific, night sky
   - For each photo: dimensions, description, best use case, overlay treatment
   - Also includes: Usage by page, overlay guidelines, quality standards, stock photo alternatives
   - Use for: Knowing what photos exist, where to use them, how to treat them (overlay, etc.)

3. **brand_reference.md**
   - Complete brand identity and design system
   - Includes: Color palette (CSS custom properties), typography (Google Fonts), logo guidelines, aesthetic direction, brand voice, spacing/borders/shadows, animations, photography style, responsive breakpoints, accessibility standards
   - Use for: Design decisions, consistency checks, copy approval, photography direction
   - Reference this before making any design or content choice

---

## Build Priority

Build the site in this order. Each phase is testable and deployable independently:

### Phase 1 (Core Product)
**Trip Demand Page** — The main feature
- Display two survey datasets (February and March) as separate tabs or sections
- Show trip cards with demand tier badges (Ready to Launch, Strong Demand, Building Momentum)
- Implement filters (by trip type) and sorting (Most Wanted, Intensity, Broad Appeal, Easiest)
- Include "Notify me" and "I want to host this" modals with form submission
- Build all 5 charts on the insights section
- Data: Pull from `/data/february_survey_data.json` and `/data/march_survey_data.json`

### Phase 2 (Secondary Core)
**Homepage** — Drive traffic, explain concept
- Hero section with headline, subheadline, stats bar
- Demand teaser (link to demand page)
- "How it works" 4-step visual
- Email signup form
- Preview of what's happening (links to What's Happening page)
- About/values section
- Footer

### Phase 3 (Engagement)
**What's Happening Page** — Recurring events and confirmed trips
- Display events and confirmed trips
- Sections: Recurring (weekly/monthly), Upcoming (next 30 days)
- Empty state if nothing confirmed
- Instagram CTA

### Phase 4 (User Data)
**Email Capture** — Collect subscribers
- Form on homepage (headline: "Get the monthly adventure intel")
- Validate email, prevent duplicates
- Save to Supabase email_subscribers table
- Show success message

### Phase 5 (Admin Integration)
**Host Interest Form** — Collect hosting submissions
- Modal on demand page ("I want to host this")
- Fields: name, contact (email/Instagram), trip name (pre-filled), ready status, timeframe, notes
- Validate required fields
- Save to Supabase host_interest table
- Show success message

### Phase 6 (Polish & Deploy)
- Test all forms and modals
- Responsive design across breakpoints
- Animation & scroll-triggered effects
- Performance optimization
- Deploy to production

---

## Key Decisions (Why We Built It This Way)

### Two Surveys, Kept Separate
February (75 respondents) and March (34 respondents) surveys show demand data. They're kept separate throughout (different tabs/sections, never mixed in charts) because mixing would skew the data — a trip's popularity might vary across the two groups, and we want to see honest signals from each cohort.

### Show Percentages, Not Raw Counts
All demand data shows % of respondents interested or % very interested. This makes data comparable across both surveys even though they have different participant counts. Raw numbers (e.g., "45 people very interested") can be shown as secondary info, but % is the primary metric.

### No User Accounts for MVP
Visitors don't create accounts. The site is public. Email signup and host interest forms are opt-in, not gated. This keeps the MVP simple and doesn't require authentication.

### Admin via Supabase
Adriel doesn't need a separate admin dashboard. He updates trips, events, email subscribers, and host submissions directly in Supabase (which has a simple GUI). This is faster than building a custom admin panel for MVP. The site pulls data from Supabase, so changes appear immediately on the live site.

### Static JSON for Trip Data (With Supabase Fallback)
Trip data starts in `/data/*.json` files. As the site grows and Adriel uses Supabase to update trips, you can either:
- Keep JSON files as static snapshots and update manually, or
- Query Supabase directly for trips, events, and host submissions (recommended)

For MVP, static JSON files are fine. For post-launch, switch to Supabase queries so Adriel's updates appear immediately without rebuilds.

### Two-Way Integration (Demand & Hosting)
The demand board shows community wants. Hosting submissions let people volunteer to lead those trips. This creates a closed loop: demand → host interest → confirmed trip → event launch.

---

## Supabase Schema (Post-Launch)

Once live, Adriel manages these tables in Supabase:

### trips
- id (auto)
- trip_name
- description
- trip_type (Hiking, Canyoneering, Water/Scuba, etc.)
- region (Moab, Zion, International, etc.)
- difficulty_level (Beginner, Intermediate, Advanced, Expert)
- estimated_group_size
- estimated_duration
- survey_source (February 2026, March 2026, Direct Request)
- votes_very_interested (int)
- votes_interested (int)
- pct_respondents_interested (float 0–100)
- status (Open, Launching, Confirmed, Completed, Archived)
- host_name (if confirmed)
- host_contact (email or Instagram)
- trip_date (YYYY-MM-DD, if confirmed)
- location (if confirmed)
- group_size (if confirmed)
- photo_url (optional)
- created_date (auto)
- updated_date (auto)

### events
- id (auto)
- event_name
- description
- event_date (YYYY-MM-DD)
- event_time (HH:MM, optional)
- location
- event_type (Social, Outdoor Activity, Community Event, Recurring)
- is_recurring (boolean)
- recurrence_rule (text, e.g., "Every Thursday at 6:30 PM")
- signup_link (optional external URL)
- image_url (optional)
- featured (boolean)
- created_date (auto)
- updated_date (auto)

### email_subscribers
- id (auto)
- email (unique)
- signup_date (auto)
- verified (boolean, default false)
- unsubscribed (boolean, default false)

### host_interest
- id (auto)
- host_name
- host_contact (email or Instagram)
- trip_name (foreign key to trips.trip_name or free text)
- ready_status (Ready to go, Exploring, Need a co-host)
- timeframe (text)
- notes (text, optional)
- submission_date (auto)

### Queries You'll Need
- Get all trips with status "Open" or "Launching"
- Get all events with event_date >= today, sorted by date
- Get all host_interest submissions, newest first
- Get all email_subscribers where verified=true and unsubscribed=false
- Get trips by trip_type (for filtering)

---

## API & Environment Variables

**Supabase Connection:**
- Store Supabase URL and anon key in environment variables (not in code)
- Use the Supabase JavaScript client library
- All queries should use row-level security (Adriel can update, everyone can read)

**Email Sending:**
- For transactional emails (trip launch, host interest acknowledgment): Use Supabase Email / SendGrid / Postmark
- For marketing emails (monthly intel): Adriel sends from his email client (Gmail, Substack, etc.) using exported subscriber list
- No need to build an email service into the site for MVP

**Forms:**
- Email signup and host interest forms use Supabase `insert()` directly (no API endpoint needed)
- Add email validation (RFC compliant) on client side
- Show error messages if insertion fails (e.g., duplicate email)

---

## File Structure (Expected)

```
/moab-beyond-site-assets
├── README.md (this file)
├── /data
│   ├── community_profile.json
│   ├── february_survey_data.json
│   ├── march_survey_data.json
│   └── trips_archive.json
├── /content
│   ├── website_copy.md
│   ├── email_templates.md
│   └── admin_guide.md
└── /design
    ├── chart_specs.md
    ├── photo_manifest.md
    └── brand_reference.md
```

The actual website code (React, Next.js, or static HTML/CSS/JS) should live in a separate repository and pull from these files.

---

## Copy Approval & Updates

All website copy is in `content/website_copy.md`. This is your source of truth. Do not rewrite or edit the copy without Adriel's approval. Changes to copy require an email or Slack message from Adriel.

**If Adriel wants to change copy:**
1. He sends you the new text (in an email or doc)
2. You update `content/website_copy.md`
3. You rebuild/redeploy the site

**Voice & Brand:** All copy follows the brand voice in `design/brand_reference.md`. If you need to write fallback/error messages or UI text not in website_copy.md, follow that guide.

---

## Deployment & Hosting

The site is static (or mostly static with Supabase data fetching). Recommended hosting:

- **Vercel** (if Next.js) — Deploy with git integration, automatic preview deployments
- **Netlify** (if static or any Node framework) — Similar to Vercel, very reliable
- **AWS Amplify** — Good if you want AWS integration

**Domain:** Point your domain to the hosting provider. Add email forwarding so emails to the domain go to Adriel.

**SSL/TLS:** All hosting providers include free HTTPS. Require it everywhere.

**CDN:** Photos should be served from a CDN (e.g., Cloudinary, AWS CloudFront) for fast load times, especially for hero images.

---

## Performance Targets

- **Page load time:** < 3 seconds on 3G
- **Largest Contentful Paint (LCP):** < 2.5 seconds
- **Cumulative Layout Shift (CLS):** < 0.1
- **First Input Delay (FID):** < 100ms

Optimize for:
- Image sizes (use WebP with JPG fallback, lazy-load below-fold images)
- Chart rendering (don't render all data at once if there are lots of trips)
- Font loading (use `font-display: swap` to prevent invisible text)
- Bundle size (split code by page)

---

## Testing Checklist

Before launch:

- [ ] All copy matches `content/website_copy.md` exactly
- [ ] Brand colors and fonts match `design/brand_reference.md`
- [ ] Charts render correctly with test data (February and March kept separate)
- [ ] Email signup form saves to Supabase and shows success message
- [ ] Host interest form saves to Supabase and shows success message
- [ ] Filters and sorting work on demand page
- [ ] Photos display with correct overlays (see `design/photo_manifest.md`)
- [ ] Mobile responsive (test on iPhone SE, iPad, desktop)
- [ ] Accessibility: Contrast passes WCAG AA, focus states visible, images have alt text
- [ ] Forms validate (email required, name required, etc.)
- [ ] Error messages are helpful and on-brand
- [ ] Animations are smooth (no jank on scroll)
- [ ] Links to Instagram/external sites work and open in new tabs
- [ ] Footer links work
- [ ] Desktop and mobile navigation work
- [ ] Page load time < 3 seconds
- [ ] No console errors
- [ ] Test on Chrome, Safari, Firefox

---

## Contact & Support

**Project Owner:** Adriel Johnson, Founder, Moab & Beyond
**Contact:** [Adriel's email]

**Questions about:**
- **Copy or brand voice:** Ask Adriel
- **Design or visual direction:** Refer to `design/brand_reference.md`, then ask Adriel if unclear
- **Site functionality:** This README and the spec documents cover it. If not covered, ask Adriel
- **Community/trip data:** Ask Adriel
- **Admin workflows:** See `content/admin_guide.md`

**Slack/Email:** Adriel is responsive on Slack and email. Expect responses within 24 hours (often faster).

---

## Next Steps

1. **Review all documents** in this package (especially `design/brand_reference.md` and `content/website_copy.md`)
2. **Set up your dev environment** (Node.js, build tool, Supabase connection)
3. **Create the homepage** (highest visibility, simplest to build)
4. **Move to Trip Demand page** (core product, most complex)
5. **Build charts** using specs from `design/chart_specs.md`
6. **Add email capture and host interest forms**
7. **Deploy to staging** and have Adriel review
8. **Polish and deploy to production**

---

## Good Luck!

You're building something real. Moab & Beyond has been organzing adventures for six years. This site captures that energy and puts it in the hands of the community. Build it well.

Questions? Ask Adriel. He knows this community inside and out and will give you good answers.

Now go make something great.

— The Moab & Beyond Team
