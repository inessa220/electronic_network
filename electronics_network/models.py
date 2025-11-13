from django.db import models


class Product(models.Model):
    """Модель Продукт."""

    name = models.CharField(max_length=100, verbose_name="Название")
    model = models.CharField(max_length=100, verbose_name="Модель")
    release_date = models.DateField(verbose_name="Дата выхода продукта на рынок")

    class Meta:
        verbose_name = "Продукт"
        verbose_name_plural = "Продукты"

    def __str__(self):
        return f"{self.name} {self.model}"


class Network(models.Model):
    """Модель Сеть."""

    name = models.CharField(max_length=150, verbose_name="Название")
    email = models.EmailField(verbose_name="Email")
    country = models.CharField(max_length=100, verbose_name="Страна")
    city = models.CharField(max_length=100, verbose_name="Город")
    street = models.CharField(max_length=100, verbose_name="Улица")
    house_number = models.CharField(max_length=10, verbose_name="Номер дома")
    products = models.ManyToManyField(Product, blank=True, verbose_name="Продукт")
    supplier = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Поставщик",
    )
    debt = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0.00,
        verbose_name="Задолженность перед поставщиком",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Время создания")
    type = models.CharField(
        max_length=20,
        choices=[
            ("factory", "Завод"),
            ("retail", "Розничная сеть"),
            ("ip", "Индивидуальный предприниматель"),
        ],
        verbose_name="Тип звена",
    )
    level = models.PositiveSmallIntegerField(default=0, verbose_name="Уровень в сети")

    class Meta:
        verbose_name = "Звено сети"
        verbose_name_plural = "Звенья сети"
        ordering = ["created_at"]

    def save(self, *args, **kwargs):
        if self.supplier:
            if self.supplier.level >= 2:
                raise ValueError("Нельзя подключить звено к объекту уровня 2 (ИП).")
            self.level = self.supplier.level + 1
        else:
            self.level = 0
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
