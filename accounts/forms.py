from django import forms
from .models import Profile

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['first_name', 'last_name', 'bio', 'profile_picture']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last Name'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Tell us something about yourself'}),
            'profile_picture': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'bio': 'Short Bio',
            'profile_picture': 'Profile Picture',
        }
