from django import forms
from .models import Service, ServiceImage, Category

class ServiceForm(forms.ModelForm):
    """
    Form for creating and editing services
    """
    class Meta:
        model = Service
        fields = ('title', 'description', 'category', 'price', 'delivery_time', 'revisions')
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Service title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 6, 'placeholder': 'Detailed description of your service'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0.01'}),
            'delivery_time': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'placeholder': 'Days'}),
            'revisions': forms.NumberInput(attrs={'class': 'form-control', 'min': '1'}),
        }


class ServiceImageForm(forms.ModelForm):
    """
    Form for uploading service images
    """
    class Meta:
        model = ServiceImage
        fields = ('image', 'is_primary')
        widgets = {
            'image': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'is_primary': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class ServiceImageFormSet(forms.BaseInlineFormSet):
    """
    Formset for multiple service images
    """
    pass


class ServiceFilterForm(forms.Form):
    """
    Form for filtering services
    """
    search = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search services...'
        })
    )
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    min_price = forms.DecimalField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Min price',
            'step': '0.01'
        })
    )
    max_price = forms.DecimalField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Max price',
            'step': '0.01'
        })
    )
    rating = forms.ChoiceField(
        required=False,
        choices=[
            ('', 'All ratings'),
            ('4', '4+ stars'),
            ('3', '3+ stars'),
            ('2', '2+ stars'),
            ('1', '1+ stars'),
        ],
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    sort = forms.ChoiceField(
        required=False,
        choices=[
            ('-created_at', 'Newest'),
            ('price', 'Price: Low to High'),
            ('-price', 'Price: High to Low'),
            ('-average_rating', 'Highest Rated'),
            ('-total_orders', 'Most Popular'),
        ],
        widget=forms.Select(attrs={'class': 'form-control'})
    )
