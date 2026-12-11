from django.contrib import admin, messages 
from django.utils.safestring import mark_safe
from .models import Sobol, Category, TagPost, Certificate

class CertificateFilter(admin.SimpleListFilter):
    title = 'Наличие сертификата'
    parameter_name = 'certificate_status'
    
    def lookups(self, request, model_admin):
        return [
            ('with_cert', 'С сертификатом'),
            ('without_cert', 'Без сертификата'),
        ]
    
    def queryset(self, request, queryset):
        if self.value() == 'with_cert':
            return queryset.filter(certificate__isnull=False)
        elif self.value() == 'without_cert':
            return queryset.filter(certificate__isnull=True)
        return queryset
    
@admin.register(Sobol)
class SobolAdmin(admin.ModelAdmin):
    list_display = ('title', 'post_photo', 'time_create', 'is_published', 'cat', 'brief_info')
    list_display_links = ('title',)
    ordering = ['-time_create', 'title']
    list_editable = ('is_published',)
    actions = ['set_published', 'set_draft']

    search_fields = ['title', 'cat__name']
    list_filter = [CertificateFilter, 'cat__name', 'is_published']

    fields = ['title', 'slug', 'content', 'photo', 'post_photo', 'is_published', 'cat', 'certificate', 'tags']
    readonly_fields = ['time_create', 'time_update', 'post_photo']
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ['tags']
 
    @admin.display(description="Краткое описание")
    def brief_info(self, sobol: Sobol):
        return f"Описание {len(sobol.content)} символов."
    
    @admin.action(description="Опубликовать выбранные записи")
    def set_published(self, request, queryset):
        count = queryset.update(is_published=Sobol.Status.PUBLISHED)
        self.message_user(request, f"Изменено {count} записи(ей).")
    
    @admin.action(description="Снять с публикации выбранные записи")
    def set_draft(self, request, queryset):
        count = queryset.update(is_published=Sobol.Status.DRAFT)
        self.message_user(request, f"{count} записи(ей) сняты с публикации!", messages.WARNING)

    @admin.display(description="Изображение")
    def post_photo(self, sobol: Sobol):
        if sobol.photo:
            return mark_safe(f"<img src='{sobol.photo.url}' width='50'>")
        return "Без фото"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    list_display_links = ('id', 'name')

@admin.display(description="Краткое описание")
def brief_info(self, sobol: Sobol):
    return f"Описание {len(sobol.content)} символов."