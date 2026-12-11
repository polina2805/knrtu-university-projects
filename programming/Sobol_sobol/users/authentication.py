from django.contrib.auth.backends import BaseBackend
from django.contrib.auth import get_user_model


class EmailAuthBackend(BaseBackend):
    """
    Бэкенд аутентификации по E-mail вместо username.
    Работает параллельно со стандартным ModelBackend.
    """
    
    def authenticate(self, request, username=None, password=None, **kwargs):
        """
        Аутентификация пользователя.
        Параметр username на самом деле содержит E-mail.
        """
        UserModel = get_user_model()
        
        try:
            user = UserModel.objects.get(email=username)
            
            if user.check_password(password):
                return user  # ✅ Успех
            return None  # ❌ Пароль не совпадает
            
        except (UserModel.DoesNotExist, UserModel.MultipleObjectsReturned):
            return None
    
    def get_user(self, user_id):
        """Получение пользователя по ID (обязательный метод)"""
        UserModel = get_user_model()
        try:
            return UserModel.objects.get(pk=user_id)
        except UserModel.DoesNotExist:
            return None