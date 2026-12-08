# Contributing to Papilio Locale

Use Python 3.11–3.14 and pip 25.1 or later. Run verification from checkout.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade 'pip>=25.1'
python -m pip install --group dev '.[all]'
python -m ruff check .
python -m ruff format --check .
python -m pyright --pythonpath "$(command -v python)"
python -m pytest
python -m build
python -m twine check --strict dist/*
```

Keep core formatting independent of the optional language and calendar
backends. Test externally visible output, invalid input, explicit locale and
zone selection, and native range or ambiguity rules. Verify the built wheel
outside the checkout. Excel is only an optional cross-package test.

## Publishing

After release approval, configure the GitHub `pypi` environment and a
[PyPI Pending Publisher](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/)
for project `papilio-locale`, owner `amupouya`, repository `papilio-locale`,
workflow `ci.yml`, and environment `pypi`. Ordinary pushes and tag checks do
not publish. Dispatch the workflow on the verified version tag with
`publish=true` to upload the verified distributions.
