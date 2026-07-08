from django.conf import settings
from django.db import models
from django.urls import reverse


class Task(models.Model):
    PRIORITY_LOW = 'Low'
    PRIORITY_MEDIUM = 'Medium'
    PRIORITY_HIGH = 'High'

    PRIORITY_CHOICES = [
        (PRIORITY_LOW, 'کم'),
        (PRIORITY_MEDIUM, 'متوسط'),
        (PRIORITY_HIGH, 'زیاد'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='tasks',
        verbose_name='کاربر',
    )
    title = models.CharField(max_length=200, verbose_name='عنوان')
    description = models.TextField(blank=True, verbose_name='توضیحات')
    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default=PRIORITY_MEDIUM,
        verbose_name='اولویت',
    )
    due_date = models.DateField(null=True, blank=True, verbose_name='تاریخ انجام')
    is_completed = models.BooleanField(default=False, verbose_name='انجام شده')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['is_completed', '-priority', 'due_date', '-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('task_list')
