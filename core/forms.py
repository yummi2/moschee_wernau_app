from django import forms
from .models import Profile, WeeklyBanner
from django.forms.widgets import ClearableFileInput

class CustomClearableFileInput(ClearableFileInput):
    initial_text = "الصورة الحالية"
    input_text = "تغيير"
    clear_checkbox_label = "إزالة الصورة"
    
class DisplayNameForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["display_name"]
        widgets = {
            "display_name": forms.TextInput(attrs={
                "class": "w-full rounded-lg border px-3 py-2",
                "dir": "auto",
                "aria-describedby": "display-name-help",
            }),
        }


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['avatar']
        widgets = {
            'avatar': CustomClearableFileInput()
        }

    def clean_avatar(self):
        img = self.cleaned_data.get("avatar")
        if img and img.size > 3 * 1024 * 1024:  # 3 MB Limit
            raise forms.ValidationError("Bild darf max. 3 MB groß sein.")
        return img
        
class WeeklyBannerForm(forms.ModelForm):
    class Meta:
        model = WeeklyBanner
        fields = ["image_url"]        

