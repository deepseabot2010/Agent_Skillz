# Agent instructions for this library

Start with README.md and catalog.json. For user installation follow docs/AGENT_SETUP.md; for an owner-authorized new skill follow docs/ADDING_SKILLS.md and docs/MAINTAINING.md. Do the requested setup, not unrelated account configuration.

- Keep skills self-contained under skills/<skill-id>/ with platform-neutral SKILL.md instructions. Host metadata is optional and must not become a dependency for another agent.
- Use only explicitly selected skills; --all is an explicit selection of the current catalog. Never import the user's installed skill collection.
- Preserve private configuration, records, credentials and actual run outputs outside this checkout. Do not bake a channel, brand, person, voice or machine path into reusable instructions.
- Inspect before executing scripts. Setup uses Python stdlib and copies files; it does not install the AI host, sign in, enable tools, grant permissions or authorize paid actions, messages, routines or live publication.
- Run python3 scripts/validate_library.py and python3 -m unittest discover -s tests -v for code/catalog changes. Use the host's official skill validator when available; it is not a runtime prerequisite. Keep the catalog and README synchronized.
- Only @deepseabot2010 maintains upstream. Public reuse does not confer write/merge/admin rights. Never invite collaborators or change security/billing as part of ordinary skill setup. Publishing repository changes requires the owner's authorization.
- Report actual results: copied, discovered, exercised and live-integrated are separate states. Never claim a host or modality was tested when it was unavailable. Reconcile ambiguous writes before retrying.
