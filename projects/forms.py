from django import forms
from .models import Project
from .validators import validate_github_url


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ("name", "description", "github_url", "status")
        widgets = {
            "status": forms.Select(choices=Project.STATUS_CHOICES),
            "description": forms.Textarea(attrs={"rows": 5}),
        }

    def clean_github_url(self):
        url = self.cleaned_data.get("github_url", "")
        validate_github_url(url)
        return url