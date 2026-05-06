from django import forms

from .models import Feedback


class FeedbackForm(forms.ModelForm):
    rating = forms.TypedChoiceField(
        choices=[(value, value) for value in range(1, 6)],
        coerce=int,
        empty_value=None,
    )

    class Meta:
        model = Feedback
        fields = ["name", "email", "message", "rating"]
        widgets = {
            "message": forms.Textarea(attrs={"rows": 5}),
        }
