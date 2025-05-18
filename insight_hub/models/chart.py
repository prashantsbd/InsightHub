from django.db import models
from .dashboard import Dashboard  # Import Dashboard model

class Chart(models.Model):
    # Define the choices for chart type
    LINE = 'line'
    BAR = 'bar'
    PIE = 'pie'
    
    CHART_TYPE_CHOICES = [
        (LINE, 'Line'),
        (BAR, 'Bar'),
        (PIE, 'Pie'),
    ]

    dashboard = models.ForeignKey(Dashboard, on_delete=models.CASCADE, null=False, related_name="charts")  # Many-to-One with Dashboard
    # Use CharField with choices
    chart_type = models.CharField(
        max_length=10, 
        choices=CHART_TYPE_CHOICES, 
        default=LINE,  # Default value if no value is provided
        null=False  # Not nullable
    )
    title = models.CharField(max_length=255, null=False)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Chart: {self.title} ({self.chart_type.name})"
