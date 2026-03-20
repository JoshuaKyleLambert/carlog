# Release Docs Output

User-visible changes:
- initial CarLog application created with auth, vehicles, maintenance events, parts tracking, and preventive schedule planning
- mobile-friendly dashboard and vehicle detail views added
- containerized local run path added

Docs updated:
- `README.md`
- `AGENTS.md`

Upgrade or rollout notes:
- first run creates SQLite tables automatically
- Docker stores database state in the `carlog-data` named volume

Known limitations:
- create/read flows only for maintenance domain objects
- no automated runtime test suite yet
- no production hardening beyond basic container packaging

Next step:
Application is ready for the next iteration: edit/delete flows, richer search/filtering, and automated tests.
