# SPDX-License-Identifier: Apache-2.0
"""Installed distribution metadata checks for runtime dependencies."""

import unittest
from importlib.metadata import requires

PACKAGE = "itambox-plugin-reference"


class ReferencePluginMetadataTests(unittest.TestCase):
    def test_installed_wheel_declares_direct_runtime_dependencies(self):
        # `requires()` reads the installed wheel's METADATA. Host-owned modules
        # (`itambox`, `core`, ...) must stay undeclared: the host supplies them.
        self.assertEqual(
            sorted(requires(PACKAGE) or []),
            [
                "django<5.3,>=5.2",
                "djangorestframework<3.19,>=3.18.3",
                "strawberry-graphql<0.342,>=0.328",
            ],
        )
