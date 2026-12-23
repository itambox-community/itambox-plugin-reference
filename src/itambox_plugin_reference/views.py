# SPDX-License-Identifier: Apache-2.0
"""Views for the reference plugin's small UI surface."""

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import FormView, TemplateView

from itambox.plugins import get_plugin_config
from itambox_plugin_reference.forms import ReferenceBarcodeForm

PLUGIN_NAME = "itambox_plugin_reference"


def _settings_context():
    """Shared template context: label plus secret presence, never the secret."""

    return {
        "display_label": get_plugin_config(PLUGIN_NAME, "display_label"),
        "secret_configured": bool(
            get_plugin_config(PLUGIN_NAME, "integration_secret")
        ),
    }


class ReferenceStatusView(LoginRequiredMixin, TemplateView):
    template_name = "itambox_plugin_reference/status.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(_settings_context())
        return context


class ReferenceBarcodeView(LoginRequiredMixin, FormView):
    """Example page: ITAMbox form markup plus the native barcode scanner."""

    template_name = "itambox_plugin_reference/scan.html"
    form_class = ReferenceBarcodeForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(_settings_context())
        context.setdefault("scanned_value", "")
        return context

    def form_valid(self, form):
        value = form.cleaned_data.get("barcode") or form.cleaned_data.get("note")
        return self.render_to_response(
            self.get_context_data(form=form, scanned_value=value)
        )
