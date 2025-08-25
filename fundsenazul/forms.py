from django import forms
from .models import beneficiario

class BeneficiarioForm(forms.ModelForm):
    class Meta:
        model = beneficiario
        fields = '__all__'