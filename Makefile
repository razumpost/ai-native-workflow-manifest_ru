.PHONY: verify harness-check

harness-check:
	python3 scripts/harness_check.py --root .

verify: harness-check
	@echo "ALL MANIFEST REPOSITORY CHECKS PASSED"
