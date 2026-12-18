FAMILY ?= ..

.PHONY: install uninstall test test-family test-callers
install:
	@python3 install.py

uninstall:
	@python3 install.py --uninstall

test:
	@python3 -m unittest discover -s tests -v

test-callers:
	@python3 -B tests/family.py "$(FAMILY)"

test-family: test test-callers
