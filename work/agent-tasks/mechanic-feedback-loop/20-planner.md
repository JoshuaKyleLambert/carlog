# Planner Output

Summary:
First iteration should improve service-record readability without changing the schema. Focus on information already captured but not visible enough in the UI.

Scope:
- show due-now or miles-remaining text on vehicle schedule items
- make dashboard due-soon entries more explicit
- expose part replacement mileage and notes in maintenance history
- relabel service performer context to read naturally

Non-goals:
- new database fields
- new vehicle metadata categories
- workflow changes to create/edit forms

Assumptions:
- the quickest domain win is better read-side visibility, not more input fields

Plan:
1. Update schedule item rendering to show due state and miles remaining.
2. Improve dashboard due-soon labels.
3. Expand maintenance part rows to include mileage and notes when present.
4. Adjust performer copy on maintenance history cards.
5. Verify with the containerized test suite.

Risks:
- template changes may need small style updates to avoid clutter on mobile

Acceptance criteria:
- schedule cards clearly show whether work is due now or how many miles remain
- maintenance history cards show part mileage and notes when available

Next step:
Coder should implement the read-side visibility improvements.
