from django.db import models
from django.forms import CharField


class ChronoHub(models.Model):
    watch_name = models.CharField(max_length=200)
    mechanism_type = models.CharField(max_length=200)
    time_zone = models.CharField(max_length=200)
    price_USD = models.DecimalField(max_digits=10, decimal_places=2)
    release_date = models.DateField()

    class Meta:
        db_table = 'chronohub'
        ordering = ['-release_date']
        verbose_name = 'ChronoHub'
        verbose_name_plural = 'ChronoHubs'

