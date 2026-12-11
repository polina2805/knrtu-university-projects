from django.shortcuts import render, redirect
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth import login
from django.urls import reverse_lazy
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegisterUserForm, LoginUserForm, ProfileUserForm, UserPasswordChangeForm
from django.views.generic.edit import CreateView 
from django.urls import reverse_lazy 
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic.edit import UpdateView
from django.contrib.auth import get_user_model
from django.contrib.auth.views import PasswordChangeView
from django.conf import settings 


class LoginUser(LoginView):
    """Класс-представление для входа пользователя (на основе LoginView)"""
    
    form_class = AuthenticationForm
    
    template_name = 'users/login.html'
    
    extra_context = {'title': "Авторизация"}
    
    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        if next_url:
            return next_url
        return reverse_lazy('home')


class RegisterUser(CreateView):
    """Класс-представление для регистрации нового пользователя"""
    
    form_class = RegisterUserForm
    
    template_name = 'users/register.html'
    
    extra_context = {'title': "Регистрация"}
    
    success_url = reverse_lazy('users:login')  


class ProfileUser(LoginRequiredMixin, UpdateView):
    model = get_user_model()
    form_class = ProfileUserForm
    template_name = 'users/profile.html'
    
    extra_context = {
        'title': "Профиль пользователя",
        'default_image': settings.DEFAULT_USER_IMAGE,  
    }
    
    def get_success_url(self):
        return reverse_lazy('users:profile')
    
    def get_object(self, queryset=None):
        return self.request.user
    
    
class UserPasswordChange(PasswordChangeView):
    """Класс для смены пароля с кастомной формой и шаблоном"""
    
    form_class = UserPasswordChangeForm
    
    template_name = 'users/password_change_form.html'
    
    success_url = reverse_lazy('users:password_change_done')
    
    extra_context = {'title': "Изменение пароля"}