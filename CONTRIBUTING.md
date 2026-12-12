# Contributing

## Local checks

Development tools are separate from the installable skills. Use Node.js 24, Python 3.12, Git and GNU Make. From the repository root:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
npm ci --ignore-scripts
bash tools/install-checks.sh
make check
```

The installer verifies SHA-256 checksums and places actionlint and Gitleaks in `.tools/` on Linux x86-64. On other platforms install those two executables on `PATH`. Make adds local tools to `PATH` automatically.

| Command                | Scope                                                                                                             |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------- |
| `make lint`            | Ruff, Prettier, markdownlint, ESLint (including embedded UI scripts), actionlint                                  |
| `make format`          | Apply Ruff fixes and formatting, then Prettier                                                                    |
| `make validate`        | Reference validator (`skills-ref`), catalog, links, metadata, form IDs, reachable resources and example knowledge |
| `make test`            | Python regression tests, including releases in a temporary Git repository                                         |
| `make security`        | Gitleaks against Git history and current skill files, with redaction                                              |
| `make commits`         | Check the last commit, or pass `BASE=origin/main` for a range                                                     |
| `make check`           | All checks above except formatting and browser tests                                                              |
| `make test-e2e`        | Run the [Lavish onboarding test](readme/workspace-discovery.md#local-checks-for-contributors)                     |
| `make release-preview` | Show the proposed version and notes without writing files                                                         |

For browser tests use `node_modules/.bin/playwright-core install chromium` or set `CHROMIUM` to a local executable. CI runs independent checks on pushes and pull requests. The browser test runs for relevant changes and can be dispatched manually.

Keep the entry point within 500 lines and 750 words, each reference within 1,600 words, and all Markdown within a skill within 8,500 words. These are size limits, not token measurements. Link each reference and asset from a reachable skill document.

## Releases

Use Conventional Commits. The first release is `v0.1.0`. After that, `fix:` and `perf:` bump patch, `feat:` bumps minor, and `!` or a `BREAKING CHANGE:` footer bumps major. The highest applicable change since the latest reachable version tag wins. Documentation, tests and maintenance alone produce no release. Merge commits are ignored; use a conventional squash title when squashing.

After successful CI on `main`, the release job updates `VERSION`, every skill's `metadata.version` and `CHANGELOG.md`. It pushes a release commit and lightweight tag atomically, then creates the GitHub Release. The workflow token must be allowed to write contents, push to `main` and create `v*` tags. Branch rules still apply. If publication fails after the tag was pushed, create the release from that existing tag using the matching changelog section; do not increment the version again.

## New skills

Follow the [authoring guide](readme/authoring.md). Each skill should solve a specific problem and clearly describe when it should be used.

## Change checklist

- [ ] The change has a clear purpose and scope.
- [ ] Skill metadata and structure follow the Agent Skills specification.
- [ ] Links point to existing files.
- [ ] Installable skills contain no `TODO` markers, secrets, or private data.
- [ ] The skill catalog in `README.md` is up to date.
- [ ] Documentation and instructions are in English; runtime output defaults to English and adapts to the user's language.
- [ ] Completed checks and known limitations are documented.

## Pull requests

Describe the purpose, scope, and verification of the change. When changing a skill's behavior, include an expected usage example and a case where it should not activate.

Do not copy third-party materials without checking their license and attribution requirements.
