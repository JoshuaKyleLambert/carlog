# Planner Output

Summary:
Second iteration should improve preventive maintenance planning speed and consistency by adding preset templates to the schedule form.

Scope:
- add a small set of common maintenance presets
- let users apply a preset to the schedule form client-side
- keep all preset logic in code and avoid schema changes

Non-goals:
- user-defined custom templates
- automatic schedule generation for all vehicles
- database-backed preset storage

Assumptions:
- client-side preset application is sufficient for v1 and keeps the change small

Plan:
1. Define practical preset data for common mileage-based services.
2. Expose the preset options in the schedule form.
3. Add JavaScript to populate title, interval, description, planned parts, and priority.
4. Verify the authenticated flow still passes in the container.

Risks:
- preset descriptions can become too generic if they are not written in practical automotive language

Acceptance criteria:
- the schedule form offers preset choices
- choosing a preset populates the form with realistic default maintenance content

Next step:
Coder should implement the preset-driven preventive maintenance planner.
