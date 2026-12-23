# SPDX-License-Identifier: Apache-2.0
"""Example form that reuses ITAMbox form markup and the native barcode scanner."""

from django import forms


class ReferenceBarcodeForm(forms.Form):
    """Barcode or note entry.

    The host scanner binds to ``#audit-open-scanner-btn`` and writes the scanned
    code into the input with the host id ``barcode-scan-input``; keep that id
    and the overlay ids in ``scan.html`` if the native camera overlay should
    fill this field.
    """

    barcode = forms.CharField(
        label="Barcode (EAN / GTIN)",
        max_length=14,
        required=False,
        help_text="Scan with the camera button or type the value manually.",
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "id": "barcode-scan-input",
                "inputmode": "numeric",
                "autocomplete": "off",
                "autocapitalize": "off",
                "spellcheck": "false",
                "placeholder": "Scan or enter barcode",
            }
        ),
    )
    note = forms.CharField(
        label="Note",
        max_length=120,
        required=False,
        widget=forms.TextInput(
            attrs={"class": "form-control", "autocomplete": "off"}
        ),
    )

    def clean(self):
        cleaned_data = super().clean()
        if not cleaned_data.get("barcode") and not cleaned_data.get("note"):
            raise forms.ValidationError("Enter a barcode or a note.")
        return cleaned_data
