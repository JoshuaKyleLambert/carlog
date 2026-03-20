APP=run.py

.PHONY: run
run:
	python3 $(APP)

.PHONY: init
init:
	python3 -m compileall app run.py

.PHONY: db-upgrade
db-upgrade:
	docker compose run --rm dev flask db upgrade

.PHONY: db-revision
db-revision:
	@if [ -z "$(MESSAGE)" ]; then echo "usage: make db-revision MESSAGE='add-something'"; exit 1; fi
	docker compose run --rm dev flask db migrate -m "$(MESSAGE)"

.PHONY: task
task:
	@if [ -z "$(NAME)" ]; then echo "usage: make task NAME=my-task"; exit 1; fi
	./scripts/new-agent-task.sh "$(NAME)" "$(AGENTS)"

.PHONY: docker-up
docker-up:
	docker compose up --build

.PHONY: docker-dev
docker-dev:
	docker compose up --build dev

.PHONY: docker-down
docker-down:
	docker compose down

.PHONY: docker-test
docker-test:
	docker compose run --rm dev python -m unittest tests.test_app
