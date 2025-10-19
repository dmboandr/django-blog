from django.db import models
from django.conf import settings
from django.utils import timezone
from django.urls import reverse
from taggit.managers import TaggableManager

# Create your models here.

# cd mysite
# python manage.py runserver

class Post(models.Model):
    class Status(models.TextChoices):
        DRAFT = "DF", "Draft"
        PUBLISHED = "PB", "Published"

    title = models.CharField(max_length=250)
    slug = models.SlugField(max_length=250)  # django-reinhardt-biografy
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='blog_posts'
    )
    body = models.TextField()
    publish = models.DateTimeField(default=timezone.now())
    updated = models.DateTimeField(default=timezone.now())

    tags = TaggableManager()

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["-publish"]
        indexes = [models.Index(fields=["publish"])]
    # функция внутри класса называется методом
    def get_absolute_url(self):
        return reverse("post_detail",
                       kwargs={
                           'year': self.publish.year,
                           'month': self.publish.month,  # или self.publish.strftime('%m') для двузначного формата
                           'day': self.publish.day,  # или self.publish.strftime('%d')
                           'slug': self.slug
                       }
                       )


"""
python manage.py makemigrations
python manage.py migrate
"""

class Comment(models.Model):
    # primary key - первичный ключ
    # foreign key - вторичный ключ
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="comments"
    )

    name = models.CharField(max_length=250)
    email = models.EmailField()
    body = models.TextField()
    created = models.DateTimeField(default=timezone.now())
    updated = models.DateTimeField(default=timezone.now())
    active = models.BooleanField(default=True)

    # методы - это функции внутри классов (self)
    # спецметоды - это специальные методы, они имеют другой цвет
    # в их названии в начале и в конце есть __
    def __str__(self):  # это чтобы легче ориентироваться в админке
        return f"Комментарий оставлен {self.name} к {self.post}"

    def __ge__(self, other):  # greater or equal >=
        if self.body >= other.body:  # это просто так
            return f"{self.body} оказался более объемным или равным комментарием по количеству символов"

