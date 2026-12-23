# authz-review-kit-ci

Course-specific, isolated copy of [authz-review-kit](https://github.com/zechbirth/authz-review-kit), an offline toolkit for reviewing authorization matrices and test evidence. No live systems are accessed by the tool; example inputs contain only synthetic data.

## Development

Requires Python 3.12 or later.

```sh
python -m unittest discover -s tests -v
python -m pip install ruff==0.11.13 build==1.2.2.post1
ruff check reviewkit tests
python -m build
python -m reviewkit --help
```

## Continuous integration and delivery

Every pull request and push to `main` runs lint, unit tests, packaging, and a smoke test of the installed wheel. A successful push to `main` publishes the tested wheel and source archive in [GitHub Releases](https://github.com/zechbirth/authz-review-kit-ci/releases) with a unique version tag. Commit messages containing `#skip` suppress publishing, not verification.

The original project remains unchanged; this repository is dedicated to Full Stack Open Continuous Integration exercises 21–22.
