from django import views
from django.db import models
# Create your models here.

class SiteInfo(models.Model):
    title = models.CharField(max_length=255, verbose_name = "Название сайта")
    description = models.TextField(verbose_name = "Описание сайта")
    logo = models.ImageField(upload_to='site_info/', verbose_name = "Логотип")
    phone_number = models.CharField(max_length=20, verbose_name = "Номер телефона")
    email = models.EmailField(verbose_name = "Email")
    address = models.CharField(max_length=255, verbose_name = "Адрес")

    class Meta:
        verbose_name = "Информация о сайте"
        verbose_name_plural = "Информация о сайте"