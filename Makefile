export PATH := $(CURDIR)/.venv/bin:$(CURDIR)/.tools:$(CURDIR)/node_modules/.bin:$(PATH)
PRETTIER_FILES := "**/*.{md,html,json,cjs,js,yml,yaml}" ".prettierrc.json"

.PHONY: check lint format validate test test-e2e security commits release-preview

check: lint validate test security commits

lint:
	ruff check .
	ruff format --check .
	prettier --check $(PRETTIER_FILES)
	markdownlint-cli2
	eslint .
	actionlint

format:
	ruff check --fix .
	ruff format .
	prettier --write $(PRETTIER_FILES)

validate:
	python3 tools/validate.py
	python3 -I skills/workspace-discovery/scripts/validate_knowledge.py examples/workspace-knowledge --budget 50

test:
	python3 -m unittest discover -s tests

test-e2e:
	node tests/lavish.cjs

security:
	gitleaks git --redact --no-banner
	gitleaks dir --redact --no-banner skills

commits:
	@if [ -n "$(BASE)" ]; then commitlint --from "$(BASE)" --to HEAD; else commitlint --last; fi

release-preview:
	python3 tools/release.py
