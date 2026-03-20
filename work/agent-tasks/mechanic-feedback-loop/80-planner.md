# Planner Output

Summary:
Third iteration should extend vehicle profiles with a compact set of enthusiast-grade metadata fields that materially improve maintenance context.

Scope:
- add engine, drivetrain, fuel type, and tire size fields to the vehicle model and form
- render those fields on the vehicle detail page when present
- update automated tests for the richer vehicle profile

Non-goals:
- full factory option tracking
- VIN decoding
- arbitrary custom fields

Assumptions:
- these four fields provide high value without turning the profile into a registry

Plan:
1. Add nullable columns for engine, drivetrain, fuel type, and tire size.
2. Extend create/edit vehicle forms.
3. Render the values on the vehicle detail page.
4. Adjust tests to exercise the richer profile flow.
5. Verify with the containerized suite.

Risks:
- existing SQLite databases will not auto-migrate old schemas without manual reset in this v1 setup

Acceptance criteria:
- users can enter the new vehicle metadata
- the vehicle detail page shows the new metadata cleanly

Next step:
Coder should implement the richer vehicle profile fields and test updates.
