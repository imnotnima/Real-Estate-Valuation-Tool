from django.db import models

class Property(models.Model):
    neighborhood = models.CharField(max_length=100)
    area = models.IntegerField(help_text="Area in square meters")
    room = models.IntegerField()
    price = models.DecimalField(max_digits=15, decimal_places=2)

    parking = models.BooleanField(default=False)
    warehouse = models.BooleanField(default=False)
    elevator = models.BooleanField(default=False)



    def __str__(self):
        return f"{self.neighborhood} - {self.area}sqm"