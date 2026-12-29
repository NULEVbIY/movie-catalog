# Only this project's image, container and volume.
IMAGE := nule-movie-catalog
ROOT := $(abspath $(dir $(lastword $(MAKEFILE_LIST))))
.PHONY: build run stop logs test
build:
	docker build -t $(IMAGE) "$(ROOT)"
run:
	docker run --rm -d --name $(IMAGE) -p 127.0.0.1:8100:8000 -v "$(ROOT)/app:/app/app" -v nule-movie-data:/data $(IMAGE) uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
stop:
	docker stop $(IMAGE)
logs:
	docker logs --tail 50 $(IMAGE)
test:
	docker exec -i $(IMAGE) python - < "$(ROOT)/tests/test_api.py"
