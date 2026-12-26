# SPDX-License-Identifier: Apache-2.0
"""Checks for the template context shared by plugin pages and panels."""

import unittest

from django.test import SimpleTestCase, override_settings

from itambox_plugin_reference.context import settings_context

PLUGIN_NAME = "itambox_plugin_reference"


class SettingsContextTests(SimpleTestCase):
    @override_settings(
        PLUGINS_RESOLVED_CONFIG={
            PLUGIN_NAME: {
                "display_label": "Shared label",
                "integration_secret": "never-render-this-value",
            }
        }
    )
    def test_returns_label_and_secret_presence_without_the_secret_value(self):
        context = settings_context()

        self.assertEqual(
            context,
            {"display_label": "Shared label", "secret_configured": True},
        )
        self.assertNotIn("never-render-this-value", repr(context))

    @override_settings(PLUGINS_RESOLVED_CONFIG={PLUGIN_NAME: {"display_label": "Shared label"}})
    def test_missing_secret_is_reported_as_not_configured(self):
        self.assertEqual(
            settings_context(),
            {"display_label": "Shared label", "secret_configured": False},
        )


if __name__ == "__main__":
    unittest.main()
