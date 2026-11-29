from django.db import models

# Create your models here.

from django.db import models

class RocketLaunch(models.Model):
    rocket_name = models.CharField(max_length=100, verbose_name="Nazwa rakiety")
    description = models.TextField(verbose_name="Opis startu")
    launch_date = models.DateField(verbose_name="Data startu")
    is_successful = models.BooleanField(default=True, verbose_name="Czy udany?")
    location = models.CharField(max_length=150, verbose_name="Miejsce startu")

    def __str__(self):
        return f"{self.rocket_name} - {self.launch_date}"