from django import forms
from .models import FaultReport


class FaultReportForm(forms.ModelForm):
    class Meta:
        model = FaultReport
        fields = ["title", "description", "category", "location", "photo"]
        labels = {
            "title": "Titre", "description": "Description",
            "category": "Catégorie", "location": "Lieu", "photo": "Photo (facultatif)",
        }
        widgets = {"description": forms.Textarea(attrs={"rows": 5})}


class PriorityForm(forms.ModelForm):
    class Meta:
        model = FaultReport
        fields = ["priority"]
        labels = {"priority": "Priorité"}
