# cosmic-wiki

Source of the [COSMIC Lab wiki](https://github.com/cosmiclab-unige/cosmic-wiki/wiki).

- Pages live in [`wiki/`](wiki/) as Markdown files. The file name is the page name.
- On every push to `main` that touches `wiki/`, the [Publish wiki](.github/workflows/publish-wiki.yml) workflow mirrors the folder into the GitHub wiki.
- **Edit through pull requests, not in the wiki web UI.** UI edits are overwritten by the next sync.

See [wiki/Contributing.md](wiki/Contributing.md) for conventions.

> The repository and its wiki are **public**. No credentials, network details, unpublished results or personal data.
