SCENARIO ?= winter-reception
PYTHON ?= python
.PHONY: validate test build release
validate:
	$(PYTHON) scripts/rudolph.py validate --scenario $(SCENARIO)
test:
	$(PYTHON) -m pytest -q
build:
	$(PYTHON) scripts/rudolph.py build --scenario $(SCENARIO)
release:
	$(PYTHON) scripts/rudolph.py release --scenario $(SCENARIO)
