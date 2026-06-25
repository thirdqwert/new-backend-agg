from django.db import models


class Category(models.Model):
    title = models.CharField(max_length=300, verbose_name="Название категории")
    title_uz = models.CharField(max_length=300, null=True, blank=True, verbose_name="Название категории на узбекском")
    slug = models.SlugField(default='', verbose_name="Slug название")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.title
    

class Source(models.Model):
    title = models.CharField(max_length=300, verbose_name="Название источника")
    image = models.ImageField(upload_to="sourceLogos/", verbose_name="Логотип источника")


class Subcategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="subcategories", verbose_name="Категория подкатегории")
    title = models.CharField(verbose_name="Название подкатегории")
    title_uz = models.CharField(max_length=300, null=True, blank=True, verbose_name="Название подкатегории на узбекском")
    slug = models.SlugField(default='', verbose_name="Slug название")
    
    class Meta:
        verbose_name = "Подкатегория"
        verbose_name_plural = "Подкатегории"

    def __str__(self):
        return self.title


class News(models.Model):
    title = models.CharField(max_length=67, verbose_name="Название новости")
    title_uz = models.CharField(max_length=67, null=True, blank=True, verbose_name="Название новости на узбекском")
    short_title = models.CharField(max_length=67, verbose_name="Краткое название новости")
    short_title_uz = models.CharField(max_length=67, null=True, blank=True, verbose_name="Краткое название новости на узбекском")
    category = models.ForeignKey(Category, on_delete=models.PROTECT, verbose_name="Категория новости")
    subcategory = models.ForeignKey(Subcategory, null=True, blank=True, on_delete=models.PROTECT, verbose_name="Подкатегория новости")
    source = models.ForeignKey(Source, null=True, blank=True, on_delete=models.PROTECT, verbose_name="Источник")
    source_link = models.CharField(default=None, blank=True, null=True, verbose_name="Ссылка на иточник")
    desc = models.TextField(verbose_name="Ознакомительное описание")
    desc_uz = models.TextField(null=True, blank=True, verbose_name="Ознакомительное описание на узбекском")
    content = models.TextField(verbose_name="Html код для страницы")
    content_uz = models.TextField(null=True, blank=True, verbose_name="Html код для страницы для узбекского")
    views = models.IntegerField(default=0, verbose_name="Количество просмотров новости")
    preview = models.ImageField(upload_to="news/previews/", verbose_name="Превью изображение")
    main_image = models.ImageField(upload_to="news/main/", verbose_name="Главное изображение")
    second_image = models.ImageField(upload_to="news/main/", default=None,null=True, blank=True, verbose_name="Второе изображение")
    third_image = models.ImageField(upload_to="news/main/", default=None,null=True, blank=True, verbose_name="Тертье изображение")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата и время создания")
    video = models.FileField(upload_to="news/main/vids/", null=True, blank=True, verbose_name="Видео новости")
    isPinned = models.BooleanField(default=False, verbose_name="Закреплено")

    class Meta:
        verbose_name = "Новость"
        verbose_name_plural = "Новости"


class Image(models.Model):
    title = models.CharField(max_length=300, verbose_name="Название изображение")
    image = models.ImageField(upload_to="allImages", verbose_name="Изображения")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата и время создания")


    class Meta:
        verbose_name = "Изображение"
        verbose_name_plural = "Изображения"
        ordering = ["-created_at"]


class Audio(models.Model):
    title = models.CharField(max_length=300, verbose_name="Название аудио")
    audio = models.FileField(upload_to="allAudio", verbose_name="Аудио")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата и время создания")

    class Meta:
        verbose_name = "Аудио"
        verbose_name_plural = "Аудио"
        ordering = ["-created_at"]