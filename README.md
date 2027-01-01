# `con/spectus` (Data)

Configuration of `con/spectus` for `CodyCBakerPhD`.

This repository records the GitHub Actions runs of the repositories it is configured for, every hour.
The web page of [spectus](https://github.com/CodyCBakerPhD/spectus) shows them: https://CodyCBakerPhD.github.io/spectus/?source=CodyCBakerPhD/spectus-data

## Branches

| Branch | Holds |
| --- | --- |
| `main` | The [scan](docs/workflow_runs/README.md), the schemas, and the workflows that run it. |
| `config` | Only `config.json`: which organizations and repositories to scan. Change it through a pull request, which is checked against the schema. |
| `data` | Only `data/{owner}/{repository}/{YYYYMM}.jsonl`: one record per workflow run, appended by the scan. |
| `viewer` | The same records joined into a few files for the web page, replaced after every scan. |

## Setup

1. Put a `config.json` on a branch of its own named `config`, such as:

   ```bash
   git switch --orphan config
   cat > config.json <<'JSON'
   {
       "organizations": [],
       "repositories": [
           "CodyCBakerPhD/spectus"
       ]
   }
   JSON
   git add config.json && git commit -m "Configured the scan" && git push -u origin config
   ```

2. Optionally, add a repository secret named `SPECTUS_TOKEN` holding a personal access token.
   The workflow's own token works for public repositories, but it is allowed only 1,000 REST requests and 1,000 GraphQL points an hour.
   A personal access token gets 5,000 of each, and only with one do unchanged repositories cost nothing.
   A fine-grained token with read-only access to public repositories is enough.
3. Run **Scan workflow runs** once by hand from the Actions tab.
   The first scan looks back 90 days, and creates the `data` and `viewer` branches.

Another optional secret, `CODECOV_TOKEN`, reports the test coverage to [Codecov](https://codecov.io).

## Your own

To record other repositories, copy this one (with **Use this template**, or as a fork) under any name, and follow the setup above.
It has to be public, since the page reads it without signing in.
Then open the page with `?source=` and the name of your copy; `?source=dandi` is short for `?source=dandi/spectus-data`.
