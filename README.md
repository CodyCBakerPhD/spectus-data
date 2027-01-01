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

2. Optionally, [add a token of your own](#a-token-of-your-own).
3. Run **Scan workflow runs** once by hand from the Actions tab.
   The first scan looks back 90 days, and creates the `data` and `viewer` branches.

### A token of your own

The workflow's own token is allowed 1,000 REST requests and 1,000 GraphQL points an hour, which is enough for a few repositories.
A personal access token gets 5,000 of each, and only with one do unchanged repositories cost nothing.
Add one before listing whole organizations:

1. Open [Settings > Developer settings > Personal access tokens > Tokens (classic)](https://github.com/settings/tokens/new?description=spectus-data%20scan) and generate a new **classic** token.
2. **Select no scopes at all.** Without any, a classic token can read public information and nothing else, which is all that the scan needs.
3. Choose an expiration. Once it has expired, scans fail with `401` until it is replaced.
4. Where an organization enforces SAML single sign-on, click **Configure SSO** next to the token and authorize it.
5. Add the token [as a repository secret](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets) named `SPECTUS_TOKEN`.

A fine-grained token will not do: GitHub [does not support them](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#fine-grained-personal-access-tokens-limitations) for check runs, which is where the times of a run's jobs come from.

If GitHub refuses a token something, the summary of the scan says what.
The runs in question are looked up again by later scans, for up to 35 days, so nothing is lost if the token is replaced by then.

### Coverage

An optional secret, `CODECOV_TOKEN`, reports the test coverage to [Codecov](https://codecov.io).

## Your own

To record other repositories, make a repository of your own from this one, and follow the setup above in it:

- with [**Use this template**](https://github.com/CodyCBakerPhD/spectus-data/generate), which starts one with a copy of `main`; or
- as a fork, of the `main` branch only.
  GitHub turns scheduled workflows off in a fork: enable `Scan workflow runs` and `Validate config` in its Actions tab.

It has to be public, since the page reads it without signing in.
If it is called `spectus-data`, as is usual, `?source=` and your name opens the page on it: `?source=dandi` is short for `?source=dandi/spectus-data`.
