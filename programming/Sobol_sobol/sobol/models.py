from django.db import models
from django.urls import reverse 
from django.contrib.auth import get_user_model

class Category(models.Model):
    name = models.CharField(max_length=100, db_index=True, verbose_name="Категория")
    slug = models.SlugField(max_length=255, unique=True, db_index=True, verbose_name="URL")
    
    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
    
    def get_absolute_url(self):
        return reverse('category', kwargs={'cat_slug': self.slug})
    
    def __str__(self):
        return self.name
    
class TagPost(models.Model):
    tag = models.CharField(max_length=100, db_index=True)
    slug = models.SlugField(max_length=255, unique=True, db_index=True)
    
    def get_absolute_url(self):
        return reverse('tag', kwargs={'tag_slug': self.slug})
    
    def __str__(self):
        return self.tag
    

class PublishedModel(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_published=1)
    

def translit_to_eng(s: str) -> str:
    d = {
        'а': 'a', 'б': 'b', 'в': 'v', 'г': 'g', 'д': 'd',
        'е': 'e', 'ё': 'yo', 'ж': 'zh', 'з': 'z', 'и': 'i',
        'к': 'k', 'л': 'l', 'м': 'm', 'н': 'n', 'о': 'o',
        'п': 'p', 'р': 'r', 'с': 's', 'т': 't', 'у': 'u',
        'ф': 'f', 'х': 'h', 'ц': 'c', 'ч': 'ch', 'ш': 'sh',
        'щ': 'shch', 'ь': '', 'ы': 'y', 'ъ': '', 'э': 'e',
        'ю': 'yu', 'я': 'ya', ' ': '-'
    }
    return "".join(map(lambda x: d.get(x.lower(), x), s))
    
class Sobol(models.Model):
    class Status(models.IntegerChoices):
        DRAFT = 0, 'Черновик'
        PUBLISHED = 1, 'Опубликовано'

    title = models.CharField(max_length=255, verbose_name="Заголовок")
    slug = models.SlugField(max_length=255, unique=True, db_index=True, verbose_name="URL")
    content = models.TextField(blank=True, verbose_name="Текст статьи")
    time_create = models.DateTimeField(auto_now_add=True, verbose_name="Время создания")
    time_update = models.DateTimeField(auto_now=True, verbose_name="Время изменения")


    is_published = models.BooleanField(
    choices=tuple(map(lambda x: (bool(x[0]), x[1]), Status.choices)),
    default=Status.PUBLISHED,
    verbose_name="Статус",
)
    
    author = models.ForeignKey(
        get_user_model(), 
        on_delete=models.SET_NULL,  
        null=True,  
        blank=True,  
        default=None,
        related_name='sobol_posts',  
        verbose_name="Автор"
    )
    
    photo = models.ImageField(
        upload_to="photos/%Y/%m/%d/",  
        default=None,
        blank=True,
        null=True,
        verbose_name="Фото"
    )

    cat = models.ForeignKey(
        'Category',
        on_delete=models.PROTECT,
        related_name='posts',
        verbose_name="Категория"
    )
    
    tags = models.ManyToManyField(
        'TagPost',
        blank=True,
        related_name='posts',
        verbose_name="Теги"
    )
    
    certificate = models.OneToOneField(
        'Certificate',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='sobol_item',
        verbose_name="Сертификат"
    )

    objects = models.Manager()          
    published = PublishedModel()  

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('post', kwargs={'post_slug': self.slug})
    
    def save(self, *args, **kwargs):
        # Автозаполнение slug, если он пустой
        if not self.slug:
            self.slug = translit_to_eng(self.title)
        super().save(*args, **kwargs)
    
    class Meta:
        verbose_name = 'Шуба'
        verbose_name_plural = 'Шубы'
        ordering = ['-time_create']
        
        # 🆕 Кастомные разрешения
        permissions = [
            ('publish_sobol', 'Может публиковать шубы'),
            ('moderate_comments', 'Может модерировать комментарии'),
        ]

    class PublishedModel(models.Manager):
        def get_queryset(self):
            return super().get_queryset().filter(is_published=1)
        
class Certificate(models.Model):
    """Сертификат подлинности для шубы"""
    cert_number = models.CharField(max_length=100, unique=True)  # Номер сертификата
    issue_date = models.DateField(null=True, blank=True)  # Дата выдачи
    issued_by = models.CharField(max_length=200, default='Меховая ассоциация')  # Кто выдал
    validity_period = models.CharField(max_length=100, null=True, blank=True)  # Срок действия
    
    def __str__(self):
        return f"Сертификат №{self.cert_number}"
    


class UploadFiles(models.Model):
    """Модель для хранения загруженных файлов"""
    file = models.FileField(upload_to='uploads_model/', verbose_name="Файл")
    uploaded_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата загрузки")
    description = models.CharField(max_length=255, blank=True, verbose_name="Описание")
    
    class Meta:
        verbose_name = 'Загруженный файл'
        verbose_name_plural = 'Загруженные файлы'
        ordering = ['-uploaded_at']
    
    def __str__(self):
        return f"Файл: {self.file.name}"
    
    def delete(self, *args, **kwargs):
        if self.file and os.path.isfile(self.file.path):
            os.remove(self.file.path)
        super().delete(*args, **kwargs)