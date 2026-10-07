# Community Platform

A mobile-friendly web app to help students and working members of a dispersed community find people, opportunities, and events.

## Project status

**Milestone 3 — Account and profile foundation.** Email-based accounts and optional member profiles are in the database. The homepage is in place; sign-in screens, invitations, profile editing, and member features will follow in separate steps before the 5–10 friend beta.

## Product decisions

See [docs/PRODUCT_BLUEPRINT.md](docs/PRODUCT_BLUEPRINT.md) for the V1 scope, privacy principles, and proposed technology choices.

See [docs/DEVELOPMENT_SETUP.md](docs/DEVELOPMENT_SETUP.md) for the Windows development setup.

See [docs/ACCOUNT_PROFILE_DESIGN.md](docs/ACCOUNT_PROFILE_DESIGN.md) for the account and privacy decisions.

## Development plan

1. Confirm the community name, who may join, and profile visibility.
2. Build the V1 foundation: accounts, member profiles and directory, announcements, opportunities, and events.
3. Review security and usability, then invite 5–10 trusted testers.
4. Fix issues and improve the app from their feedback.
5. Prepare a wider launch only when the community is ready.

## Budget rule

Keep development and the initial beta at **KSh 0**. Choose free/open-source tools and free hosting tiers only. A provider's free tier can change, so verify its current limits before any public launch; do not add a paid service without an explicit decision.

## Git workflow

Keep changes small and understandable. Use a branch for each feature or milestone, commit working increments with clear messages, and merge only after reviewing the change. Connect a GitHub remote after the owner chooses or creates the repository; never commit passwords, API keys, private member data, or real user exports.
