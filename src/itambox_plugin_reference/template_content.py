# SPDX-License-Identifier: Apache-2.0
"""Detail-page panels registered through the host template extension point."""

from django.templatetags.static import static
from django.template.loader import render_to_string
from django.utils.html import format_html

from itambox.plugins import get_plugin_config
from itambox.plugins.views import PluginTemplateContent

PLUGIN_NAME = "itambox_plugin_reference"


def _panel_context():
    """Shared panel context: label plus secret presence, never the secret."""

    return {
        "display_label": get_plugin_config(PLUGIN_NAME, "display_label"),
        "secret_configured": bool(
            get_plugin_config(PLUGIN_NAME, "integration_secret")
        ),
    }


def _head():
    return format_html(
        '<link rel="stylesheet" href="{}">',
        static("itambox_plugin_reference/plugin.css"),
    )


class ReferenceAssetPanel(PluginTemplateContent):
    """Adds the reference panel to Asset detail pages."""

    models = ["assets.asset"]

    def head(self):
        return _head()

    def right_panel(self):
        return render_to_string(
            "itambox_plugin_reference/asset_panel.html", _panel_context()
        )


class ReferenceComponentPanel(PluginTemplateContent):
    """Adds the reference panel to catalog detail pages using generic/object_detail.html."""

    models = ["inventory.component"]

    def head(self):
        return _head()

    def right_panel(self):
        return render_to_string(
            "itambox_plugin_reference/component_panel.html", _panel_context()
        )


template_extensions = [ReferenceAssetPanel, ReferenceComponentPanel]
