from django.db import models

class ChartType(models.Model):
    name = models.CharField(max_length=100, unique=True)  # Chart type name (e.g., 'line', 'bar')

    def __str__(self):
        return self.name
