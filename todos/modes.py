from django.db import models
from django.utils import timezone

class Task(models.Model):
    title = models.CharField(max_length=200, verbose_name="Заголовок задачи")
    description = models.TextField(blank=True, verbose_name="Описание задачи")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Дата создания")
    completed = models.BooleanField(default=False, verbose_name="Выполнено")

    def __str__(self):
        return self.title