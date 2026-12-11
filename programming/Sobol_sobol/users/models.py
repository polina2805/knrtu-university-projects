# 🆕 users/models.py

from django.db import models
from django.contrib.auth.models import AbstractUser  # ✅ Импортируем AbstractUser


class User(AbstractUser):
    """
    Расширенная модель пользователя.
    Наследует все стандартные поля + добавляет свои.
    """
    
    # 🆕 Фотография пользователя
    photo = models.ImageField(
        upload_to="users/%Y/%m/%d/",  # Папка с датой: users/2024/05/15/
        blank=True,
        null=True,
        verbose_name="Фотография"
    )
    
    # 🆕 Дата рождения
    date_birth = models.DateField(  # ✅ DateField, не DateTime (нам нужна только дата)
        blank=True,
        null=True,
        verbose_name="Дата рождения"
    )
    

    
    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
        ordering = ['-date_joined']
    
    def __str__(self):
        return self.username  # или f"{self.first_name} {self.last_name}"