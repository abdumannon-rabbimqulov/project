from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    """
    Form for creating a review
    """
    class Meta:
        model = Review
        fields = ('rating', 'comment', 'communication_rating', 'quality_rating', 'timeliness_rating')
        widgets = {
            'rating': forms.RadioSelect(choices=[(i, f'{i} stars') for i in range(1, 6)]),
            'comment': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Share your experience...'}),
            'communication_rating': forms.RadioSelect(choices=[(i, f'{i} stars') for i in range(1, 6)]),
            'quality_rating': forms.RadioSelect(choices=[(i, f'{i} stars') for i in range(1, 6)]),
            'timeliness_rating': forms.RadioSelect(choices=[(i, f'{i} stars') for i in range(1, 6)]),
        }
