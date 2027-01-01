# Agent instructions

- Always run `pre-commit` before committing and pushing changes
- There is no changelog here: what a change enables on data repositories goes into the `CHANGELOG.md` of [spectus](https://github.com/CodyCBakerPhD/spectus), with the pull request there that shows it
- PR titles should be human-readable and in the past tense; they should NOT use conventional commit style
- Use American English spelling everywhere (code, comments, changelog entries, and PR descriptions): "normalize" not "normalise", "color" not "colour", "behavior" not "behaviour"
- After changing a LinkML schema under `schemas/`, regenerate its JSON Schema export with `python scripts/generate_json_schemas.py`
- The `data` branch is append-only, and the web page of `spectus` reads the `viewer` branch: raise `FORMAT` in `spectus/bundle.py` when a change would break a page that is already deployed
