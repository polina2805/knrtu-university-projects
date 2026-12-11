
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Кастомная админка для расширенной модели пользователя"""
    
    # 🆕 Добавляем новые поля в отображение
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Дополнительная информация', {'fields': ('photo', 'date_birth')}),
    )
    
    # 🆕 Добавляем поля в форму создания пользователя
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Дополнительная информация', {'fields': ('photo', 'date_birth')}),
    )
    
    # 🆕 Отображаем новые поля в списке пользователей
    list_display = BaseUserAdmin.list_display + ('date_birth',)