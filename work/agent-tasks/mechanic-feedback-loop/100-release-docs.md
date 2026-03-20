# Release Docs Output

User-visible changes:
- vehicle detail pages now show clearer maintenance urgency and richer part history context
- preventive maintenance planning now includes practical quick-start service presets
- vehicle profiles now support engine, drivetrain, fuel type, and tire size metadata

Docs updated:
- `AGENTS.md`
- `README.md`

Upgrade or rollout notes:
- the live development container was used for mechanic-led review and tester verification
- containerized integration tests passed after each iteration with `docker compose run --rm dev python -m unittest tests.test_app`
- local SQLite databases created before the new vehicle metadata fields may need to be recreated because this v1 app still relies on `db.create_all()` rather than migrations

Known limitations:
- mechanic review used rendered HTML and authenticated app flows, but not visual screenshot tooling
- schedule presets are built-in defaults rather than user-managed templates
- automated coverage is still request-level rather than full browser automation

Next step:
- next valuable slices are migrations, browser-based UI tests, and richer filtering/search across maintenance history
