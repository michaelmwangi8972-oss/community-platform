# Accounts and member profiles

## Decisions for the first release

- **Sign-in identity:** use a unique email address. Django's standard password hashing, sessions, and permission system remain in place.
- **Separate profile:** keep community information in `MemberProfile`, linked one-to-one to the account. This keeps authentication identity separate from details a member may choose to share.
- **Optional fields:** display name, member type, broad location, field of study/work, skills, and a short bio can be completed later. We do not ask for a phone number, exact address, date of birth, or student records.
- **Invite-only beta:** no public sign-up route is added. Initially, an admin creates accounts and controls whether they are active. An invitation flow can be added later.
- **Admin access:** keep moderation access in Django's built-in staff, superuser, groups, and permissions. A member type such as “student” does not grant admin powers.
- **Directory access:** profiles are data only at this stage. When we build the directory, its views must require an active signed-in account, and must not expose account email addresses.

## Why decide now?

Django requires a custom account model in the first migration if the project needs one. Replacing the account model after migrations can require manual schema and data work. We have not applied migrations yet, so email sign-in can be established cleanly now.

## Current limits

This adds the data model and admin management only. It does not yet add public registration, password reset, invite links, profile editing, or a member directory. Those will be introduced as separate steps and reviewed before real member data is added.
