from django import forms
from .models import Order, OrderUpdate

class OrderForm(forms.ModelForm):
    """
    Form for creating an order
    """
    class Meta:
        model = Order
        fields = ('title', 'description', 'requirements')
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Order title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'requirements': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Detailed requirements'}),
        }


class OrderUpdateForm(forms.ModelForm):
    """
    Form for adding updates to an order
    """
    class Meta:
        model = OrderUpdate
        fields = ('message', 'attachment')
        widgets = {
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Add an update...'}),
            'attachment': forms.FileInput(attrs={'class': 'form-control'}),
        }


class OrderStatusForm(forms.ModelForm):
    """
    Form for updating order status
    """
    class Meta:
        model = Order
        fields = ('status',)
        widgets = {
            'status': forms.Select(attrs={'class': 'form-control'}),
        }
