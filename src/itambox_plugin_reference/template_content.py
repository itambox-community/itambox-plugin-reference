# SPDX-License-Identifier: Apache-2.0
"""Detail-page panels registered through the host template extension point."""

from django.template.loader import render_to_string
from django.templatetags.static import static
from django.utils.html import format_html
from itambox.plugins.views import PluginTemplateContent

from itambox_plugin_reference.context import settings_context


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
        return render_to_string("itambox_plugin_reference/asset_panel.html", settings_context())


class ReferenceComponentPanel(PluginTemplateContent):
    """Adds the reference panel to catalog detail pages using generic/object_detail.html."""

    models = ["inventory.component"]

    def head(self):
        return _head()

    def right_panel(self):
        return render_to_string("itambox_plugin_reference/component_panel.html", settings_context())


template_extensions = [ReferenceAssetPanel, ReferenceComponentPanel]
