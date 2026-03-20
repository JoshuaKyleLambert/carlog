# Task Intake

Task:
Build a containerized web application for comprehensive vehicle maintenance tracking.

Scope:
- user registration and login
- vehicle CRUD basics with make, model, year, mileage, and related metadata
- maintenance events with descriptions and multiple replaced parts
- preventive maintenance schedule with major mileage markers and planned work
- mobile-friendly UI that works vertically and horizontally

Constraints:
- repository starts empty
- choose the stack and architecture
- keep the first version practical and locally runnable in containers

Assumptions:
- single-tenant local deployment is acceptable for v1
- SQLite is acceptable for initial persistence
- server-rendered UI is sufficient for the first release

Acceptance criteria:
- a user can register, log in, and log out
- an authenticated user can add a vehicle and view its details
- an authenticated user can record a maintenance event with one or more parts
- an authenticated user can create planned maintenance milestones for a vehicle
- the app is containerized and documented well enough to run locally

Requested agents:
planner, coder, reviewer, tester, release-docs
