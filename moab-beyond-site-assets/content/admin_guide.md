# Moab & Beyond — Admin Guide

This guide walks you through maintaining the Moab & Beyond site post-launch. Most updates happen in Supabase directly. Some require developer support.

---

## Update Cadence

**Weekly:**
- Check for new host submissions (Host Interest table)
- Update trip status if hosts have confirmed dates
- Post Instagram updates about active trips/events

**Monthly:**
- Send monthly adventure intel email (see email checklist below)
- Review and archive completed trips
- Update "What's Happening" page with confirmed events for next month

**Quarterly:**
- Review community feedback and trip demand trends
- Plan next round of surveys if needed
- Update "Then vs. Now" chart if significant patterns emerge

**As-Needed:**
- Add new events to the calendar
- Respond to host interest submissions
- Update trip details if hosts make changes
- Adjust tier badges based on new demand signals

---

## Trip Status Flow

Trips move through these statuses in order:

**1. Open** — Trip is on the demand board. Waiting for a host to step up. No deadline yet.

**2. Launching** — A host has submitted interest and we're confirming details (date, location, group size). Expected launch email goes out this week.

**3. Confirmed** — Dates are locked. Everyone who said "notify me" gets the launch email with full details and host contact info.

**4. Completed** — Trip happened. Move to archive. Can surface in "This summer we did..." retrospective content.

**5. Archived** — Trip is live on the site but moved to the archive page. You can still reference it for pattern analysis but it's not active.

**How to update in Supabase:**
- Go to Supabase dashboard → trips table
- Find the trip row
- Edit the `status` column to the new status
- If updating to "Confirmed," also fill in: host_name, host_contact, trip_date, location, group_size, difficulty_level, description
- Save. The site updates automatically.

---

## How to Add New Events

Events live in a separate table from trips. Events are things that happen regularly (curry nights, rock climbing socials) or confirmed one-off activities.

**To add an event in Supabase:**

1. Go to Supabase dashboard → events table
2. Click "Insert row"
3. Fill in:
   - `event_name` — What's the event called? (e.g., "Curry Night — March 31")
   - `description` — 1–2 sentences. What will people do? Who should come?
   - `event_date` — Date in YYYY-MM-DD format
   - `event_time` — Start time (e.g., "6:30 PM"). Optional if all-day.
   - `location` — Where is it? Include address or meetup point.
   - `event_type` — Choose from: Social, Outdoor Activity, Community Event, Regular Recurring
   - `is_recurring` — Set to true if this repeats weekly/monthly. Set false if one-off.
   - `recurrence_rule` — If recurring, note the pattern (e.g., "Every Thursday at 6:30 PM")
   - `signup_link` — If there's an external signup (Meetup, signup form), paste the URL. Optional.
   - `image_url` — Link to a photo if you have one. Optional.
   - `featured` — Set to true if this should show at the top of "What's Happening"
4. Save. Events appear on the site under "What's Happening" sorted by date.

---

## How to Add New Trips to the Voting Board

New trips come from two sources: new survey data or direct asks from members who want to propose something.

**To add a trip to the demand board:**

1. Go to Supabase dashboard → trips table
2. Click "Insert row"
3. Fill in:
   - `trip_name` — Name of the trip (e.g., "Perseids Meteor Shower @ Goblin Valley")
   - `description` — 2–3 sentences describing what the trip involves, why it's cool, what to expect
   - `trip_type` — Choose from: Hiking, Camping, Canyoneering, Biking, Water/Scuba, Backpacking, International, Social, Other
   - `region` — If in Utah, specify (Moab, Zion, La Sal, etc). If international, put country.
   - `difficulty_level` — Beginner, Intermediate, Advanced, Expert
   - `estimated_group_size` — How many people could/should do this? (e.g., "8–12")
   - `estimated_duration` — "2 days" / "3–4 hours" / "1 week" — whatever fits
   - `survey_source` — Which survey did this come from? "February 2026" or "March 2026" or "Direct Request"
   - `votes_very_interested` — From survey data, how many said "very interested"? (Can update later)
   - `votes_interested` — How many said "interested"?
   - `pct_respondents_interested` — What % of survey respondents voted for this?
   - `status` — Set to "Open" to add it to the board
   - `created_date` — Today's date in YYYY-MM-DD format
   - `photo_url` — Optional. Link to a relevant photo if you have one.
4. Save. The trip appears on the demand board under "Open" status.

---

## How to Export Email List

You'll need the email list to send the monthly adventure intel and launch notifications.

**To export emails from Supabase:**

1. Go to Supabase dashboard → email_subscribers table
2. Click the three-dot menu in the top-right corner
3. Select "Download as CSV"
4. Open the CSV in your email tool (Gmail, Substack, etc.) to send
5. For transactional emails (trip launches), paste emails into the BCC field so people don't see the full list

**Fields in the table:**
- `email` — The subscriber's email address
- `signup_date` — When they subscribed
- `verified` — Have they confirmed their email? (Should be true before sending)
- `unsubscribed` — Have they opted out? (Filter these out of your export)

---

## How to See Host Interest Submissions

When someone clicks "I want to host this" and fills out the form, their submission appears in a separate table.

**To review host submissions:**

1. Go to Supabase dashboard → host_interest table
2. Read through submissions in order (newest first)
3. Each submission includes:
   - `host_name` — Their name
   - `host_contact` — Email or Instagram handle they provided
   - `trip_name` — Which trip they want to host (pre-filled from the form)
   - `ready_status` — "Ready to go" / "Exploring" / "Need a co-host"
   - `timeframe` — When they're thinking of this trip
   - `notes` — Any details they added (group size ideas, co-host name, logistics thoughts, etc.)
   - `submission_date` — When they submitted
4. **Next step:** Reach out to the host directly (email or Instagram DM) and have a conversation about the trip details, group size, dates, and any logistics. You're the connector — help them think through it.
5. Once confirmed, update the trip status to "Launching" and fill in the confirmed details in the trips table.

---

## Monthly Email Checklist

Send this email by the 28th of the month to keep people engaged.

**5 Steps:**

1. **Pull active trips** — Go to Supabase → trips table. Filter for status = "Launching" or "Confirmed". List the 2–3 most active ones with a one-liner each.

2. **Pull upcoming events** — Go to Supabase → events table. Filter for event_date > today. Grab the next 2–3 events with their dates and a one-liner.

3. **Find the most-wanted trip** — Go to Supabase → trips table. Sort by `votes_very_interested` (highest first). Pick the top one that doesn't have a host yet. Note the VI count.

4. **Open your email template** (Email 3 in email_templates.md) and fill in:
   - `[Month]` — Current month name
   - `[List 2–3 active trips...]` — From step 1
   - `[Next 2–3 events...]` — From step 2
   - `[Top trip name]` and `[VI count]` — From step 3
   - `[site URL]` — Your site's full URL

5. **Send it** — Use your email tool (Gmail, Substack, etc.) to send to your full subscriber list (exported from the email_subscribers table). Use BCC so everyone's address isn't visible.

---

## Instagram Integration Notes

Instagram is your real-time communication channel. Website is the source of truth. Instagram is where last-minute plans and community wins live.

**What to post on Instagram:**
- Trip launch announcements (when someone steps up as host)
- Event reminders (day-of or day-before for curry nights, socials)
- Trip photos and trip recaps (after events happen)
- Member spotlights and stories
- Announcements about new survey results or voting board updates

**What NOT to post:**
- Direct links to trip signup (Instagram links aren't reliable; direct them to the website instead)
- Personal drama or politics
- Anything that contradicts your trip demand data (e.g., don't hype a trip on Instagram if survey data shows low interest)

**Frequency:**
- 2–4 posts per month minimum
- More during active trip seasons (summer, spring break, fall)

**Link strategy:**
- Add your site URL to Instagram bio
- In captions, say "Full trip details at [yoursite.com]" or "See all upcoming trips at [yoursite.com]"
- Use Stories for real-time updates and behind-the-scenes

---

## What Adriel Can Do vs. What Needs a Developer

### You Can Do Yourself (via Supabase):
- Add / update / archive trips
- Add / update / archive events
- Update trip status and details
- Review host interest submissions
- Export email list
- Update event photos and descriptions
- Change trip tier badges (by updating demand signals)
- Mark trips as featured

### Needs a Developer:
- Add new filter options to the demand board
- Change the chart data or visualization style
- Update email template layouts or styling
- Fix bugs in forms or navigation
- Add new pages or sections to the site
- Modify the survey data import process
- Change how data flows from Supabase to the site
- Add new database tables or fields
- Update the site's color scheme or typography

**When to reach out:**
If you're trying to update something and can't find it in Supabase, or if something on the site isn't showing your changes after you make them, contact the developer. They can help troubleshoot or tell you if you need to wait for a rebuild.

---

## Contact & Support

**Your developer contact:** [Developer name and email]

If you have questions about:
- **Site updates** — Check this guide first, then ask your developer
- **Trip/event logistics** — That's all you
- **Email list or host submissions** — You got this
- **Community feedback** — You know your group best; use your judgment
