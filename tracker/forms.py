from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import FitnessEntry, UserProfile


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control dark-input',
            'placeholder': 'email@example.com'
        })
    )
    first_name = forms.CharField(
        max_length=50, required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control dark-input',
            'placeholder': 'Adınız'
        })
    )
    last_name = forms.CharField(
        max_length=50, required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control dark-input',
            'placeholder': 'Soyadınız'
        })
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs.setdefault('class', 'form-control dark-input')
            if field_name == 'username':
                field.widget.attrs['placeholder'] = 'İstifadəçi adı'
            elif field_name == 'password1':
                field.widget.attrs['placeholder'] = 'Şifrə'
            elif field_name == 'password2':
                field.widget.attrs['placeholder'] = 'Şifrəni təkrar daxil edin'

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data.get('first_name', '')
        user.last_name = self.cleaned_data.get('last_name', '')
        if commit:
            user.save()
            UserProfile.objects.get_or_create(user=user)
        return user


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control dark-input',
            'placeholder': 'İstifadəçi adı'
        })
        self.fields['password'].widget.attrs.update({
            'class': 'form-control dark-input',
            'placeholder': 'Şifrə'
        })


class FitnessEntryForm(forms.ModelForm):
    class Meta:
        model = FitnessEntry
        fields = ['gender', 'height', 'weight', 'neck', 'waist', 'shoulder', 'hip', 'chest', 'arm', 'forearm', 'wrist', 'thigh', 'calf']
        widgets = {
            'gender': forms.Select(attrs={'class': 'form-select dark-input'}),
            'height': forms.NumberInput(attrs={
                'class': 'form-control dark-input',
                'placeholder': 'məs: 178',
                'step': '0.1', 'min': '100', 'max': '250'
            }),
            'weight': forms.NumberInput(attrs={
                'class': 'form-control dark-input',
                'placeholder': 'məs: 75',
                'step': '0.1', 'min': '30', 'max': '300'
            }),
            'neck': forms.NumberInput(attrs={
                'class': 'form-control dark-input',
                'placeholder': 'məs: 38',
                'step': '0.1', 'min': '20', 'max': '70'
            }),
            'waist': forms.NumberInput(attrs={
                'class': 'form-control dark-input',
                'placeholder': 'məs: 82',
                'step': '0.1', 'min': '40', 'max': '200'
            }),
            'shoulder': forms.NumberInput(attrs={
                'class': 'form-control dark-input',
                'placeholder': 'məs: 120',
                'step': '0.1', 'min': '60', 'max': '200'
            }),
            'hip': forms.NumberInput(attrs={
                'class': 'form-control dark-input',
                'placeholder': 'məs: 95 (qadınlar üçün)',
                'step': '0.1', 'min': '50', 'max': '200'
            }),
            'chest': forms.NumberInput(attrs={
                'class': 'form-control dark-input',
                'placeholder': 'məs: 100',
                'step': '0.1', 'min': '50', 'max': '200'
            }),
            'arm': forms.NumberInput(attrs={
                'class': 'form-control dark-input',
                'placeholder': 'məs: 35',
                'step': '0.1', 'min': '20', 'max': '100'
            }),
            'forearm': forms.NumberInput(attrs={
                'class': 'form-control dark-input',
                'placeholder': 'məs: 30',
                'step': '0.1', 'min': '15', 'max': '80'
            }),
            'wrist': forms.NumberInput(attrs={
                'class': 'form-control dark-input',
                'placeholder': 'məs: 18',
                'step': '0.1', 'min': '10', 'max': '50'
            }),
            'thigh': forms.NumberInput(attrs={
                'class': 'form-control dark-input',
                'placeholder': 'məs: 60',
                'step': '0.1', 'min': '30', 'max': '150'
            }),
            'calf': forms.NumberInput(attrs={
                'class': 'form-control dark-input',
                'placeholder': 'məs: 40',
                'step': '0.1', 'min': '20', 'max': '100'
            }),
        }
        labels = {
            'gender': 'Cins',
            'height': 'Boy (cm)',
            'weight': 'Çəki (kg)',
            'neck': 'Boyun Ölçüsü (cm)',
            'waist': 'Bel Ölçüsü (cm)',
            'shoulder': 'Çiyin Ölçüsü (cm)',
            'hip': 'Kalça Ölçüsü (cm) — Qadınlar üçün',
            'chest': 'Sinə (cm)',
            'arm': 'Qol (cm)',
            'forearm': 'Ön qol (cm)',
            'wrist': 'Bilək (cm)',
            'thigh': 'But (cm)',
            'calf': 'Baldır (cm)',
        }

    def clean(self):
        cleaned_data = super().clean()
        gender = cleaned_data.get('gender')
        hip = cleaned_data.get('hip')
        if gender == 'F' and not hip:
            self.add_error('hip', 'Qadınlar üçün kalça ölçüsü məcburidir.')
        return cleaned_data


class UserProfileForm(forms.ModelForm):
    first_name = forms.CharField(max_length=50, required=False,
        widget=forms.TextInput(attrs={'class': 'form-control dark-input', 'placeholder': 'Adınız'}))
    last_name = forms.CharField(max_length=50, required=False,
        widget=forms.TextInput(attrs={'class': 'form-control dark-input', 'placeholder': 'Soyadınız'}))
    email = forms.EmailField(required=False,
        widget=forms.EmailInput(attrs={'class': 'form-control dark-input', 'placeholder': 'email@example.com'}))

    class Meta:
        model = UserProfile
        fields = ['bio', 'goal', 'avatar']
        widgets = {
            'bio': forms.Textarea(attrs={'class': 'form-control dark-input', 'rows': 3, 'placeholder': 'Özünüz haqqında...'}),
            'goal': forms.TextInput(attrs={'class': 'form-control dark-input', 'placeholder': 'Fitness hədəfiniz...'}),
            'avatar': forms.FileInput(attrs={'class': 'form-control dark-input'}),
        }
        labels = {
            'bio': 'Haqqımda',
            'goal': 'Hədəfim',
            'avatar': 'Profil Şəkli',
        }
