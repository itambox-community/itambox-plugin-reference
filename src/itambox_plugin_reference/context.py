# SPDX-License-Identifier: Apache-2.0
"""Template context shared by plugin pages and detail-page panels."""

from itambox.plugins import get_plugin_config

PLUGIN_NAME = "itambox_plugin_reference"


def settings_context():
    """Return the display label and whether the secret is configured.

    The secret value itself is never added to the template context.
    """

    return {
        "display_label": get_plugin_config(PLUGIN_NAME, "display_label"),
        "secret_configured": bool(get_plugin_config(PLUGIN_NAME, "integration_secret")),
    }
