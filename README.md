# Reference plugin

A separately installable reference package for extending an ITAMbox deployment. The plugin is a trusted, in-process Django application: install it only from a source you trust.

- Distribution: `itambox-plugin-reference`
- Python import / plugin name: `itambox_plugin_reference`
- Supported product range: `>=1.3,<1.4` (ITAMbox 1.3; no separate plugin API version)
- License: Apache-2.0

## Install

After a package release is published to PyPI:

```sh
pip install itambox-plugin-reference
```

Until the first PyPI publication, install the wheel attached to a GitHub Release, or build one from a source archive:

```sh
uv build --wheel
pip install dist/itambox_plugin_reference-0.3.0-py3-none-any.whl
```

The plugin is a Python package; a deployment does not need a checkout of the host or this repository. Restart the host after changing installed plugins.

## Dependencies

The wheel declares its direct third-party runtime dependencies with the same ranges the host declares for the supported product range:

- `Django>=5.2,<5.3`
- `djangorestframework>=3.18.3,<3.19`
- `strawberry-graphql>=0.328,<0.342`

Installing the wheel into the host virtualenv reuses the versions the host already locked, so the install command does not change. Host-owned modules (`itambox`, `core`, ...) are intentionally not package dependencies: ITAMbox is not distributed on PyPI and the plugin runs inside the host process. The supported host range is declared through `itambox_range` (`>=1.3,<1.4`).

## Enable and configure

Add the package name to the host's `PLUGINS` setting (or the `ITAMBOX_PLUGINS` environment variable):

```python
PLUGINS = ["itambox_plugin_reference"]
```

The required plain setting is supplied in `ITAMBOX_PLUGINS_CONFIG`. The optional secret setting is declared as secret in the schema and should be supplied through the deployment's secret-management channel using its per-key override:

```sh
ITAMBOX_PLUGINS_CONFIG='{"itambox_plugin_reference":{"display_label":"Reference status"}}'
ITAMBOX_PLUGIN_ITAMBOX_PLUGIN_REFERENCE_INTEGRATION_SECRET='<injected-by-secret-manager>'
```

The UI and asset panel report only whether the secret setting is configured; they never render its value. Do not put real secrets in source control.

## Extension points in this package

The implementation is pinned to the host revision used by CI and verified with its executable plugin test helper. The host's versioned API Reference marks the manifest, settings schema, template/menu/viewset/GraphQL declarations, URLconf, permission targets, and verification helper Stable; the example's plugin-owned model uses the host `ExplicitScopeManager` and scopes the GraphQL query explicitly. Everything not listed in the API Reference stays private.

| Extension point | Example in this package | Host documentation |
|---|---|---|
| Tenant-owned model and migrations | `models.py`, `migrations/0001_initial.py`, `migrations/0002_referenceentry_notes.py`; `ExplicitScopeManager` plus explicit `.for_scope(Scope.current())` in the GraphQL query | [Tenant model guide](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/docs/models/organization/tenant.md), [pinned tenant manager source](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/core/managers.py) |
| Detail-page template panels | `template_content.py` registers `assets.asset` (`asset_panel.html`) and `inventory.component` (`component_panel.html`); catalog detail pages inherit `generic/object_detail.html` | [Template injection guide](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/docs/plugins/hooks.md#1-template-injection), [pinned composition source](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/itambox/plugins/assembly.py) |
| Shared Plugins navigation item | `navigation.py` | [Navigation guide](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/docs/plugins/hooks.md#2-sidebar-navigation), [pinned composition source](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/itambox/plugins/assembly.py) |
| Plugin UI page in the host layout | `urls.py`, `views.py` and `templates/itambox_plugin_reference/status.html`, mounted under `/plugins/itambox_plugin_reference/`; the template extends `base_template|default:"layout.html"` | [UI routing guide](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/docs/plugins/hooks.md#3-web-ui-routing), [pinned URL assembly source](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/itambox/plugins/urls.py) |
| Host form markup and native barcode scanner | `forms.py`, `views.py` and `templates/itambox_plugin_reference/scan.html`: `form-label`/`form-control` markup, scanner trigger `#audit-open-scanner-btn`, overlay `#audit-scanner-modal` in `page_modals`, field id `barcode-scan-input` | [Deployment security guide](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/docs/security/deployment-security.md) |
| Read-only REST endpoint | `api/viewsets.py` and `serializers.py`, mounted under `/api/plugins/itambox_plugin_reference/entries/` | [REST resources guide](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/docs/plugins/hooks.md#4-rest-api-resources), [Stable API contract](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/docs/plugins/api_reference.md#extension-points), [pinned viewset source](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/itambox/api/viewsets.py) |
| GraphQL query | `graphql/schema.py`; query-only and protected by the model view permission | [GraphQL guide](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/docs/plugins/hooks.md#5-graphql-schema-extension), [pinned composition source](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/itambox/plugins/assembly.py) |
| Role-matrix permission target | `permissions.py` declares the plugin-owned model | [Permission targets in the API Reference](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/docs/plugins/api_reference.md#extension-points), [pinned permission-target validation](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/itambox/plugins/assembly.py), [role matrix](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/organization/forms/role_matrix.py) |
| Required and secret settings | `settings_schema` in the plugin manifest; values are read through `get_plugin_config` | [Configuration guide](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/docs/plugins/api_reference.md#configuration), [pinned settings schema and secret handling](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/itambox/plugins/settings_schema.py), [pinned configuration accessor](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/itambox/plugins/__init__.py) |
| Namespaced templates and static assets | `templates/itambox_plugin_reference/` and `static/itambox_plugin_reference/`; pages and panels load an external stylesheet without inline style or script | [Template injection guide](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/docs/plugins/hooks.md#1-template-injection), [deployment security guide](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/docs/security/deployment-security.md) |

The tests verify plugin composition through `itambox.plugins.testing.verify_plugins`, exercise tenant and token boundaries over real HTTP requests, render the Component detail page with its registered panel, check the role matrix and GraphQL query, request the plugin UI page both directly and as an HTMX-boosted navigation, and verify package assets. CI also runs the host's template linter and the plugin's CSP assertions. The pinned implementation's manifest and configuration contract lives in [`PluginConfig`](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/itambox/plugins/__init__.py) and its [test helper](https://github.com/itambox-community/itambox-webapp/blob/v1.3.0/itambox/itambox/plugins/testing.py).

## Host UI conventions this template follows

- Every plugin page extends `base_template|default:"layout.html"` and fills `title`, `extra_head`, `page_header`, `page_actions` and `content` (plus `page_modals` for overlays). Never `base.html` (it has no `content` block), never a hardcoded `layout.html`, never a standalone HTML document.
- `base.html` sets `hx-boost="true"` on `<body>` targeting `#page-content-wrapper`. The host's `base_template_processor` switches `base_template` between `layout.html` for direct loads and `base_htmx.html` for boosted swaps, so a page that hardcodes the layout returns a full document on boosted navigation.
- Template panels declare `models = ["<app_label>.<model>"]`. The `{% plugin_template_content %}` hooks live in `generic/object_detail.html` (inherited by the Asset Type and Component detail pages), `assets/assets/asset_detail.html`, `assets/requests/assetrequest_detail.html` and `base.html` (`head`, `navbar`).
- Barcode fields keep the host input id `barcode-scan-input` and the scanner trigger/overlay ids `#audit-open-scanner-btn`, `#audit-scanner-modal`, `#audit-scanner-reader`, `#audit-close-scanner-btn`. The host scanner fills the field and dispatches `input` and `change`; manual entry and keyboard-wedge scanners keep working unchanged.

## Pitfalls collected from real plugins

- A plugin page that extends `base.html` renders an empty shell with HTTP 200; a hardcoded `layout.html` or a standalone document returns a full `<!DOCTYPE html>` document on boosted navigation and breaks the swap. Use `base_template|default:"layout.html"`.
- `{{ form.as_p }}` does not match ITAMbox form presentation; render the host form markup so labels, help text and errors land in the standard positions.
- `AssetType` stores the product image in `image`, not `model_image`; writing `model_image` raises `AttributeError` at create time.
- `Manufacturer.slug` is required and unique; slugify before creating a manufacturer, or the second new manufacturer fails with a blank-slug uniqueness violation.
- Map specifications to the ITAMbox Core Vocabulary instead of free-form spec keys, normalize units and choice values, and never store a model name in `BrandPartCode`.

## Compatibility

The manifest declares one product compatibility range, `>=1.3,<1.4`. This accepts the 1.3 release line — the line CI verifies — and intentionally does not declare a separate plugin API version. The plugin's own release version is independent of the product range. Earlier host lines remain available through prior plugin releases, for example 0.2.0 (`>=1.1,<1.3`). A single pinned host line keeps the reference repository and its quickstart simple; the declared range matches the line CI actually tests.

The current CI host pin is ITAMbox `v1.3.0`, commit `21ce9213fc4d6277c4d84c13ee1470ac9fc178c2`. The Stable plugin API manifest (`scripts/plugin_api_manifest.json`) is unchanged across the 1.1 to 1.3 lines, so adding a new minor line needs a range bump, the CI host pin and a requalification rather than an API migration. The declared range covers only host lines verified by CI; an unchanged API manifest alone does not widen it. The pin is recorded in `.github/workflows/ci.yml`.

## Run the Python lint and format checks

Python source, migrations and tests are linted and format-checked with Ruff. The version is pinned in the `dev` dependency group and the rules are configured in `pyproject.toml`. CI runs both checks in the `lint` job on every pull request and push to `main`:

```sh
uv sync --locked --group dev
uv run --locked --no-sync ruff format --check .
uv run --locked --no-sync ruff check .
```

Run `uv run --locked --no-sync ruff format .` and `uv run --locked --no-sync ruff check --fix .` to apply the automatic fixes locally.

## Run the plugin verification tests

The tests use the host-provided `itambox.plugins.testing.verify_plugins` helper. The host application is not a pip-installable distribution; use a source checkout at the same immutable ref as CI and let `uv` install its locked dependencies. On Ubuntu, install the native LDAP build prerequisites first; CI does this automatically:

```sh
sudo apt-get update
sudo apt-get install --no-install-recommends -y build-essential libldap2-dev libsasl2-dev libssl-dev
```

The integration suite requires PostgreSQL 16. Set `ITAMBOX_DB_*` to a disposable test database, enable this plugin, and provide the required `display_label` value. Then run from the plugin repository root:

```sh
git clone https://github.com/itambox-community/itambox-webapp.git itambox-webapp
git -C itambox-webapp checkout 21ce9213fc4d6277c4d84c13ee1470ac9fc178c2
uv sync --project itambox-webapp --locked --group dev
uv build
uv pip install --python itambox-webapp/.venv/bin/python dist/*.whl
ITAMBOX_ENV=dev ITAMBOX_PLUGINS=itambox_plugin_reference \
  ITAMBOX_PLUGINS_CONFIG='{"itambox_plugin_reference":{"display_label":"Plugin test"}}' \
  PYTHONPATH=itambox-webapp/itambox \
  uv run --project itambox-webapp --locked --no-sync \
  pytest -c itambox-webapp/pyproject.toml tests -q
uv run --project itambox-webapp --locked --no-sync \
  djlint src/itambox_plugin_reference/templates --check --lint
```

On Windows, pass `itambox-webapp/.venv/Scripts/python.exe` to `uv pip install`; use the host source directory in `PYTHONPATH` with the platform's path separator. The CI workflow is the canonical, Linux-tested version of these steps.

### Coverage gate

CI runs the same suite under `coverage.py` (installed with the host's locked `dev` group) and reports the result as a step summary table, `coverage.xml` and an `htmlcov/` artifact. The gate is configured in `pyproject.toml`: only the `itambox_plugin_reference` package is measured, branch coverage is enabled, generated migrations are omitted, and the total must stay at or above the `fail_under` threshold in `[tool.coverage.report]`. A run below the threshold fails the job.

To measure locally, run the test command above as `python -m coverage run --rcfile=pyproject.toml -m pytest ...` (instead of invoking `pytest` directly) and then `python -m coverage report --show-missing`, each through `uv run --project itambox-webapp --locked --no-sync`.

## Release process

1. Update the package version in `src/itambox_plugin_reference/__init__.py` and add a `CHANGELOG.md` entry.
2. Push a matching `vX.Y.Z` tag for a commit whose mandatory CI checks are green. The `Release` workflow first runs the mandatory checks from `ci.yml` as a reusable workflow against the tagged commit; only after they pass does it build a wheel and source distribution and attach both to a GitHub Release. It does not publish to PyPI.
3. After reviewing the GitHub Release, a maintainer may run the `Publish to PyPI` workflow manually with that tag. It also runs the mandatory checks from `ci.yml` against the selected tag before building and uploading. It uses PyPI Trusted Publishing (OIDC); no API token is stored in this repository.

The release gate applies to tags created after it was introduced; older tags keep the workflow stored in their commit. Publishing an older tag runs the current mandatory checks from `main` against that tag, so it fails closed if the tag does not satisfy them.

Before the first PyPI publication, a maintainer must create or claim the PyPI project `itambox-plugin-reference` and configure a Trusted Publisher with:

- Owner: `itambox-community`
- Repository: `itambox-plugin-reference`
- Workflow: `publish.yml`
- GitHub environment: `pypi`

The GitHub repository must have an environment named `pypi`. Configure required reviewers there if publication should require a second explicit approval. The workflow has only `id-token: write` for OIDC and `contents: read`; it does not need a PyPI token or other repository secret. No PyPI upload has been performed for this scaffold.
