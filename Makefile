.PHONY: lint validate

lint:
	docker run --rm -v "$(CURDIR):/repo" -w /repo node:22-alpine sh -c "apk add --no-cache git >/dev/null && npx --yes awesome-lint"

validate:
	python3 scripts/validate.py
