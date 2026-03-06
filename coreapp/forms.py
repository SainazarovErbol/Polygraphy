from django import forms
from .models import Material, Category, News


class MaterialUploadForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = ['title', 'file', 'category']  # название, файл, категория
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название материала'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'file': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

    def clean_file(self):
        file = self.cleaned_data.get('file')
        if file:
            if not file.name.endswith(('.pdf', '.doc', '.docx')):
                raise forms.ValidationError("Можно загружать только PDF или Word файлы")
            if file.size > 10 * 1024 * 1024:  # ограничение на 10 МБ
                raise forms.ValidationError("Файл слишком большой (максимум 10МБ)")
        return file


class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        fields = ['title', 'content', 'image', 'video']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
        }
