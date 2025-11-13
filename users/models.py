from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Модель Пользователь."""

    is_active = models.BooleanField(default=True, verbose_name="Активность")
    is_employee = models.BooleanField(default=False, verbose_name="Сотрудник")

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
        ordering = ["is_active", "is_employee"]

    def __str__(self):
        return self.username
