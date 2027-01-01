# Agent instructions

- Always run `pre-commit` before committing and pushing changes
- Leave a short description of the change or addition in the top `# Upcoming` section of the `CHANGELOG.md`; include the GitHub PR link at the end of each entry in the format `([#N](https://github.com/CodyCBakerPhD/spectus-data/pull/N))`
- Keep changelog entries concise: one sentence each, two at the very most. Say what changed and, where it is not obvious, why; leave implementation details, reasoning, and exhaustive lists of options or labels to the PR description
- PR titles should be human-readable and in the past tense; they should NOT use conventional commit style
- Use American English spelling everywhere (code, comments, changelog entries, and PR descriptions): "normalize" not "normalise", "color" not "colour", "behavior" not "behaviour"
- After changing a LinkML schema under `schemas/`, regenerate its JSON Schema export with `python scripts/generate_json_schemas.py`
- The `data` branch is append-only, and the web page of `spectus` reads the `viewer` branch: raise `FORMAT` in `spectus/bundle.py` when a change would break a page that is already deployed
