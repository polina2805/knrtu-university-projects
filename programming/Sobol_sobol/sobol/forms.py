from django import forms
from django.core.exceptions import ValidationError
from .models import Sobol, Category, Certificate, TagPost


class AddPostForm(forms.ModelForm):
    cat = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        empty_label="Категория не выбрана",
        label="Категория"
    )
    certificate = forms.ModelChoiceField(
        queryset=Certificate.objects.all(),
        empty_label="Без сертификата",
        label="Сертификат",
        required=False
    )

    class Meta:
        model = Sobol
        fields = ['title', 'slug', 'content', 'photo', 'is_published', 'cat', 'certificate', 'tags']
        
        labels = {
            'title': 'Заголовок',
            'slug': 'URL',
            'content': 'Контент',
            'is_published': 'Статус',
        }
        
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input'}),
            'slug': forms.TextInput(attrs={'class': 'form-input'}),
            'content': forms.Textarea(attrs={'cols': 60, 'rows': 10, 'class': 'form-input'}),
        }

    def clean_title(self):
        """Кастомная валидация заголовка: длина + допустимые символы"""
        title = self.cleaned_data['title']
        
        if len(title) > 50:
            raise ValidationError('Длина заголовка превышает 50 символов')
            
        ALLOWED_CHARS = (
            "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЬЫЪЭЮЯ"
            "абвгдеёжзийклмнопрстуфхцчшщыъэюя"
            "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            "abcdefghijklmnopqrstuvwxyz"
            "0123456789- "
            "!\"'(),.:;?[]"
        )
        if not (set(title) <= set(ALLOWED_CHARS)):
            raise ValidationError("Недопустимые символы в заголовке.")
            
        return title
    

class UploadFileForm(forms.Form):
        file = forms.FileField(
        label="Выберите файл",
        help_text="Макс. размер: 10 МБ"
    )