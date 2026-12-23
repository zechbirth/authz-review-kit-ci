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

