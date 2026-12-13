from django import forms
from .models import Donation, ContactMessage

class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = ["contribution_type", "donor_name", "email", "phone", "organization_name",
                  "amount", "payment_method", "transaction_id", "payer_account", "payment_note"]
        widgets = {
            "contribution_type": forms.Select(attrs={"class": "form-select"}),
            "donor_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Your full name"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "Email address"}),
            "phone": forms.TextInput(attrs={"class": "form-control", "placeholder": "Mobile number"}),
            "organization_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Company / organization name (CSR only)"}),
            "amount": forms.NumberInput(attrs={"class": "form-control", "min": "1", "step": "0.01", "placeholder": "Amount in BDT"}),
            "payment_method": forms.Select(attrs={"class": "form-select"}),
            "transaction_id": forms.TextInput(attrs={"class": "form-control", "placeholder": "Transaction/reference ID (if available)"}),
            "payer_account": forms.TextInput(attrs={"class": "form-control", "placeholder": "Sender mobile/account number"}),
            "payment_note": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Optional note"}),
        }

    def clean_amount(self):
        amount = self.cleaned_data["amount"]
        if amount <= 0:
            raise forms.ValidationError("Please enter an amount greater than zero.")
        return amount

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "subject": forms.TextInput(attrs={"class": "form-control"}),
            "message": forms.Textarea(attrs={"class": "form-control", "rows": 5}),
        }
