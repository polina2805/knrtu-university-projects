from django import template
from sobol.models import Sobol, Category, TagPost

register = template.Library()

# Простой тег (без изменений)
@register.simple_tag()
def get_categories():
    return views.cats_db

# Включающий тег: добавляем аргумент cat_selected
@register.inclusion_tag('sobol/list_categories.html')
def show_categories(cat_selected_id=0):
    # Читаем все категории из БД
    cats = Category.objects.all()
    return {"cats": cats, "cat_selected": cat_selected_id}

#Новый тег для вывода всех тегов в сайдбаре
@register.inclusion_tag('sobol/list_tags.html')
def show_all_tags():
    return {"tags": TagPost.objects.all()}