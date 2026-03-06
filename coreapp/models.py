from django.contrib.auth.models import User
from django.db import models
from ckeditor.fields import RichTextField


class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    photo = models.ImageField(upload_to='teachers/', blank=True)

    def __str__(self):
        return self.name


class News(models.Model):
    title = models.CharField(max_length=200)
    content = RichTextField()
    date = models.DateField(auto_now_add=True)
    image = models.ImageField(upload_to='news/', blank=True)
    video = models.FileField(upload_to='news_videos/', blank=True, null=True)

    def __str__(self):
        return self.title


class Page(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.title


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Material(models.Model):
    is_teachers_only = models.BooleanField(
        default=False,
        verbose_name="Только для преподавателей",
        help_text="Если отмечено, материал будет виден только авторизованным преподавателям"
    )
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to='materials/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title




class Schedule(models.Model):
    teacher = models.OneToOneField(User, on_delete=models.CASCADE)
    content = models.TextField()

    def __str__(self):
        return f"Расписание {self.teacher.username}"
