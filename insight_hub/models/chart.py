from django.db import models
from .dashboard import Dashboard  # Import Dashboard model
from .chart_type import ChartType  # Import ChartType model

class Chart(models.Model):
    dashboard = models.ForeignKey(Dashboard, on_delete=models.CASCADE, null=False, related_name="charts")  # Many-to-One with Dashboard
    chart_type = models.OneToOneField(ChartType, on_delete=models.CASCADE, null=False)  # One-to-One with ChartType
    title = models.CharField(max_length=255, null=False)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Chart: {self.title} ({self.chart_type.name})"
