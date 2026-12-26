# Changelog

All notable changes to this project are recorded here.

## Unreleased

- Narrow `itambox_range` to `>=1.3,<1.4` so the declared compatibility covers only the host line CI verifies (ITAMbox 1.3). The 0.3.0 entry keeps its historical declaration; earlier host lines remain available through prior releases such as 0.2.0.
- Gate GitHub Release and PyPI publication on the mandatory CI checks: both workflows call `ci.yml` as a reusable workflow against the tagged commit before building, and pin the same uv 0.14.0 as CI. The gate applies to tags created after this change; publishing an older tag runs the current checks from `main` against it and can fail closed.
- Declare the direct runtime dependencies (`Django`, `djangorestframework`, `strawberry-graphql`) in the package metadata with the host's supported ranges and regenerate `uv.lock`, so `uv lock --check` verifies real dependencies. Host-owned imports (`itambox`, `core`, ...) stay intentionally undeclared because the host provides them.
- Share one template context helper (`context.py`) between the plugin UI pages and the detail-page panels.
- Expose the `notes` model field in the REST serializer and the GraphQL type so both API examples match the model.

## 0.3.0 - 2026-12-23

- Raise `itambox_range` to `>=1.1,<1.4` for the ITAMbox 1.3 release line and move the CI host pin to ITAMbox `v1.3.0` (`21ce9213`).
- Render the plugin UI page inside the host layout (`base_template|default:"layout.html"` with `title`, `extra_head`, `page_header`, `page_actions`, `content` and `page_modals`) so direct loads and HTMX-boosted navigation both work.
- Register the reference panel for `inventory.component` in addition to `assets.asset`, exercising catalog detail pages that inherit `generic/object_detail.html`.
- Add the barcode form example (`forms.py`, `views.py`, `scan.html`): host form markup plus the native scanner overlay (`#audit-open-scanner-btn`, `#audit-scanner-modal`, input id `barcode-scan-input`).
- Add regression tests for the boosted-navigation partial, the barcode form page and the Component detail panel.
- Document the host UI conventions and the pitfalls collected from real plugins in the README.

## 0.2.0 - 2026-12-21

- Update `itambox_range` to `>=1.1,<1.3` for the ITAMbox 1.1 / 1.2 release lines.
- Migrate `ReferenceEntry` from `TenantScopingManager` to `ExplicitScopeManager` and scope the GraphQL query explicitly via `.for_scope(Scope.current())`.
- Add migration `0002_referenceentry_notes` (`notes` field) so upgrade/rollback qualification exercises plugin migrations end to end.
- Update CI host pin to ITAMbox `v1.1.2` (`4da3cd90`) and `uv` `0.13.15`.

## 0.1.0 - 2026-12-21

- Add the installable reference plugin package and its initial compatibility manifest.
- Exercise the tenant-scoped model, template panel, shared navigation item, plugin UI, read-only REST API, GraphQL query, role permission target, schema-validated settings, and namespaced static/template assets.
- Add PostgreSQL-backed plugin integration tests and host template/CSP checks.
- Add host-helper CI and tag-driven GitHub Release / maintainer-triggered PyPI Trusted Publishing workflows.
- No package has been published to PyPI yet.
