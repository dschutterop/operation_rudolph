SCENARIO ?= winter-reception
PYTHON ?= python
PROFILE ?= color
.PHONY: validate test build release design-preview
validate:
	$(PYTHON) scripts/rudolph.py validate --scenario $(SCENARIO)
test:
	$(PYTHON) -m pytest -q
build:
	$(PYTHON) scripts/rudolph.py build --scenario $(SCENARIO) --profile $(PROFILE)
release:
	$(PYTHON) scripts/rudolph.py release --scenario $(SCENARIO) --profile $(PROFILE)
design-preview:
	$(PYTHON) scripts/rudolph.py design-preview --profile $(PROFILE)
