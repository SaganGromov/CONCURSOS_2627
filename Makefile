.PHONY: validate test check-links checksums

validate: test
	python scripts/validate_repo.py

test:
	python -m unittest discover -s tests -v

check-links:
	python scripts/check_links.py

checksums:
	cd provas && find originais -type f -name '*.pdf' -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS
