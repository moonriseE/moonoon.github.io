from django.db import models

# Create your models here.

class Maininfo(models.Model):
    heder_a_1 = models.CharField(max_length=50, verbose_name="1 ссылка хедера", blank=True, null=True, default='Главная')
    heder_a_2 = models.CharField(max_length=50, verbose_name="2 ссылка хедера", blank=True, null=True, default='Сервер поддержки')
    heder_a_3 = models.CharField(max_length=50, verbose_name="3 ссылка хедера", blank=True, null=True, default='Документация')

    hero_info = models.CharField(max_length=50, verbose_name="Встречающая надпись", blank=True, null=True, default='Ваш универсальный помощник')
    addbutton = models.CharField(max_length=50, verbose_name="Кнопка для добавления", blank=True, null=True, default='Добавить на сервер')
    addbutton_link = models.CharField(max_length=50, verbose_name="Ссылка для добавления", blank=True, null=True)

    add_bot_text_1 = models.CharField(max_length=100, verbose_name="Текст снизу большой", blank=True, null=True, default='Заинтересовал бот?')
    add_bot_text_2 = models.CharField(max_length=150, verbose_name="Текст снизу поменьше", blank=True, null=True, default='Тогда скорее добавь его на сервер!')

    footer_text = models.TextField(verbose_name="Текст для футера", blank=True, null=True)

    icon = models.ImageField(upload_to='icon/', blank=True, null=True)
    text_logo = models.ImageField(upload_to='logo/', blank=True, null=True)
    logo  = models.ImageField(upload_to='logo/', blank=True, null=True)

    class Meta:
        verbose_name = "Информаия"
        verbose_name_plural = "Основная информация"

    def __str__(self):
        return self.heder_a_1


class Possibilities(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")

    class Meta:
        verbose_name = "Возможность"
        verbose_name_plural = "Возможности"

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название категории")
    priority = models.IntegerField(default=1, verbose_name="Приоритет")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ['priority']  # Сортировка по приоритету

    def __str__(self):
        return self.name

class Command(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название команды")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="commands", verbose_name="Категория")
    description = models.TextField(verbose_name="Описание")
    example = models.TextField(verbose_name="Пример", blank=True, null=True)

    class Meta:
        verbose_name = "Команда"
        verbose_name_plural = "Команды"

    def __str__(self):
        return self.name