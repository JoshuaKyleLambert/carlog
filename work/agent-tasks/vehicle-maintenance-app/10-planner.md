# Planner Output

Summary:
Build a Flask application with server-rendered templates, session-based authentication, SQLite persistence, and Docker packaging. The UI will use a rugged automotive-inspired design system with responsive cards and stacked forms.

Scope:
- auth flows: register, login, logout
- dashboard with vehicle summaries and due schedule visibility
- vehicle create and detail views
- maintenance events with nested part rows submitted in a single form
- preventive schedule entries tied to vehicles
- Dockerfile, compose file, requirements, and README

Non-goals:
- multi-user sharing of vehicles
- file uploads and receipt images
- notifications, reminders, or calendar sync
- production-grade secrets management and cloud deployment

Assumptions:
- v1 can use SQLite stored in a mounted volume
- manual dynamic part rows via simple client-side JavaScript are enough
- editing and deleting records can be deferred if create/read flows are solid

Plan:
1. Create Flask app package, config, models, auth, and application factory.
2. Implement user, vehicle, maintenance event, maintenance part, and schedule item models.
3. Add routes and templates for auth, dashboard, vehicle creation, vehicle detail, event creation, and schedule creation.
4. Add responsive styling and small JavaScript for repeatable part inputs.
5. Add Docker assets and setup documentation.
6. Run syntax checks and light execution verification, then review for defects.

Risks:
- nested part submission can create empty rows if validation is weak
- schedule due calculations need sensible defaults for initial mileage data
- server-rendered forms can become brittle if field naming is inconsistent

Acceptance criteria:
- auth and core create/read flows function with persisted data
- a maintenance event can contain multiple parts with part-level metadata
- due schedule items are visible for the user’s vehicles
- layout remains usable on narrow mobile screens

Next step:
Coder should implement the application scaffold and end-to-end feature set described above.
