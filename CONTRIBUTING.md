# Contributing to Varne

Varne is written by hand. The docs are fully vibecoded. We welcome hand-written contributions and decline vibecoded submissions.

To report a bug, suggest a change, or request a missing application, [open an issue](https://github.com/narevai/varne/issues/new/choose). For a bug, include the Varne version, how to reproduce it, and what you expected to see.

## Run Varne locally

**The dev container is the preferred way to work on Varne.** It runs `make install` automatically when you create it, so the development environment should work out of the box.

With Docker running and the Dev Containers extension installed, open your clone in VS Code or an editor of your choice and choose **Dev Containers: Reopen in Container**. Once setup finishes, run the following command from the repository root in the container terminal to start Varne with a sample stack.

```bash
DEMO_MODE=true make dev
```

Open [localhost:8000](http://localhost:8000) to see the dashboard. Demo mode resets its sample data at startup. To connect your own Docker host, use `make dev` and follow the [quickstart](docs/oss/varne/getting-started/quickstart.mdx).

The NiceGUI pages live in [src/varne/ui](src/varne/ui) and the API routes in [src/varne/api](src/varne/api). Both run in the same process.

## Add an application to the catalog

1. Add the application name, its Docker image aliases, and its logo if available to [selfhosted.py](src/varne/catalog/selfhosted.py).
2. If the hosted subscription is missing from [hosted.py](src/varne/catalog/hosted.py), add the service and plan names, its logo if available, and the monthly USD price for one seat on its most popular plan. Link to the provider’s pricing page and note any billing condition, such as an annual commitment.
3. In [equivalents.py](src/varne/catalog/equivalents.py), map the application name to the hosted service ID. Several applications can share a service ID.
4. Update the [supported applications table](docs/oss/varne/self-hosted/supported-apps.mdx) and run `pytest tests/unit/catalog`.

## Check your changes

For Python changes, run the same checks as CI from the repository root:

```bash
make check
make test
```

`make check` runs Ruff and basedpyright. Use `make format` to apply formatting and lint fixes. The test suite runs with network access blocked and replays recorded provider responses.

For documentation changes, edit the Mintlify pages in [docs/](docs). With Node.js and npm installed, run `make docs` to preview the site and `make docs-check` to check links.

## Open a pull request

Fork the repository and make your changes on a branch. In the pull request, describe what changed, link any related issue, and list the checks you ran. Include tests for behavior changes and update the documentation when the change affects users.

All contributions follow the [Code of Conduct](CODE_OF_CONDUCT.md).
