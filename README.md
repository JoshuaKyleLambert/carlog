# CarLog

CarLog is a containerized Flask web application for tracking vehicle maintenance history, replaced parts, and preventive mileage milestones.

## Features

- account registration, login, and logout
- vehicle profiles with nickname, make, model, year, mileage, VIN, plate, and notes
- maintenance events with service date, description, labor cost, shop details, and multiple parts
- preventive maintenance scheduling with mileage targets, priority, recurring intervals, and planned parts
- responsive interface tuned for phone and desktop layouts

## Stack

- Flask
- Flask-Login
- Flask-Migrate
- Flask-SQLAlchemy
- PostgreSQL
- Docker and Docker Compose

## Run Locally With Docker

```bash
docker compose up --build
```

Open `http://localhost:5000`.
The application container runs `flask db upgrade` on startup and connects to the local Postgres container.

## Development Container

Run the live development container with the repo mounted into the container:

```bash
make docker-dev
```

Open `http://localhost:5001`.

Run the integration test suite in the development container:

```bash
make docker-test
```

## Deploy To Render

This repo includes a Render Blueprint in [render.yaml](/home/josh/carlog/render.yaml) for a free hobby deployment:

- one Docker web service named `carlog`
- one free Render Postgres database named `carlog-db`
- generated `SECRET_KEY`
- `DATABASE_URL` wired from the Render Postgres internal connection string
- health check path at `/health`

Deploy steps:

1. Push the repo to GitHub.
2. In Render, connect your GitHub account.
3. Create a new Blueprint and select this repository.
4. Review the generated `carlog` web service and `carlog-db` database.
5. Deploy the Blueprint.

Notes for the free plan:

- free web services spin down after 15 minutes of inactivity
- free Render Postgres databases expire after 30 days
- the app runs migrations on startup with `flask db upgrade`

You can also use a Deploy to Render button once the repo is public:

```md
[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/JoshuaKyleLambert/carlog)
```

## Run Locally Without Docker

1. Create a Python environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Start the app:

```bash
python3 run.py
```

Open `http://localhost:5000`.

## Convenience Commands

```bash
make init
make run
make docker-up
make docker-dev
make docker-test
make db-upgrade
make task NAME="brake-service"
```

To override the default agent sequence:

```bash
make task NAME="diagnose-misfire" AGENTS="planner tester coder reviewer tester release-docs"
```

## Core Data Model

- `User`: account owner
- `Vehicle`: the tracked vehicle profile, including enthusiast-grade service context fields
- `MaintenanceEvent`: a service visit or maintenance action tied to a vehicle
- `MaintenancePart`: a replaced or installed part tied to a maintenance event
- `ScheduleItem`: a planned mileage milestone tied to a vehicle

## Current Limitations

- PostgreSQL is now the intended runtime database
- records can be created, edited, viewed, and deleted across the main maintenance flows
- there are no attachments, reminders, or service receipt uploads yet

## Migrations

Schema changes are managed through Flask-Migrate/Alembic in [migrations/env.py](/home/josh/carlog/migrations/env.py).

Create a new migration:

```bash
make db-revision MESSAGE="describe-change"
```

Apply migrations:

```bash
make db-upgrade
```
