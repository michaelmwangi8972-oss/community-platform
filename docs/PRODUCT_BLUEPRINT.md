# Community Platform — Product Blueprint (Draft 1)

## Purpose

Give students and working members of a dispersed community one trusted, phone-friendly place to find one another, share useful opportunities, and keep up with community announcements and events. The product should make community knowledge easier to discover than a fast-moving group chat.

## People and access

- **Student members:** maintain a simple profile, find peers and professionals, and browse opportunities and events.
- **Working and professional members:** share a profile, skills, career opportunities, and (if they choose) mentoring availability.
- **Community admins/moderators:** invite or approve members, publish and review shared content, respond to reports, and manage access.
- **Visitors:** no access to member details; V1 is invite-only.

## V1 — the first useful release

1. **Invite-only accounts and sign-in.** Admin-approved membership; secure password handling and account recovery.
2. **Member profiles and directory.** Name, member type, broad location, study/work field, skills, and optional bio. Search and simple filters.
3. **Announcements.** Admin-published community updates.
4. **Opportunity board.** Jobs, internships, attachments, scholarships, and training, with category, location, deadline, and source link.
5. **Events.** Upcoming community events with date, location/online details, and organizer contact through a safe link.
6. **Basic moderation.** Admin content review, report option, and a way to remove content or suspend access.

Keep V1 deliberately focused. Do not launch direct messaging, payments/fundraising, exact-location mapping, or public profiles in the first release.

## Later, after the beta shows a need

- Mentorship matching and member-to-member introductions.
- Polls, suggestions, and community project/help listings.
- Member-submitted opportunities with moderation and expiry reminders.
- Calendar export, saved opportunities, and installable PWA support.
- Additional language support and accessibility improvements.

## Privacy and security principles

- Collect only information needed for the community features; make optional fields truly optional.
- Keep the site private by default. Do not expose phone numbers, email addresses, exact addresses, or student records in the directory.
- Let each member review and edit their profile; provide a clear way to request account removal.
- Restrict admin tools to approved admins; validate and encode user-submitted text; protect sessions and forms; use HTTPS for any hosted release.
- Provide report and moderation paths, and establish simple rules before inviting testers.
- Use fictional/sample information during development. Never commit credentials, exports, or real member data to Git.
- Before collecting real member data, agree on who administers it, what is collected, how long it is kept, and how members can get it corrected or removed.

## Proposed KSh 0 technology stack

- **Application:** Python with Django. It gives a learner a structured path and includes established account, admin, and form features, reducing the amount of security-sensitive code we need to invent.
- **Pages:** Django templates with HTML and CSS; add only small amounts of JavaScript where it helps. Make the site responsive for phones from the beginning.
- **Local database:** SQLite while learning and building the first version.
- **Hosted database:** PostgreSQL when preparing a hosted beta, if a suitable free tier is available at that time.
- **Version control:** Git locally; GitHub for a private source repository and review workflow if the user has an account.
- **Hosting:** decide after the local app works. Select a provider only after checking its current free-tier limits, data handling, and sleep/storage constraints. The project must remain usable without a paid plan during development.

## Beta success signals

With 5–10 invited friends, check whether they can join, complete a profile without oversharing, find a relevant person/opportunity/event, and understand how to report a problem. Ask what they would return to use. Fix confusing or unsafe behavior before expanding access.

## Open decisions for the owner

- Community name and first launch language.
- Who is eligible to join and how an invite is verified.
- Whether members' names and broad location are visible to all approved members.
- Which community admins will moderate the beta.
