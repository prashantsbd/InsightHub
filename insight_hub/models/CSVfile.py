from django.db import models
from .chart import Chart  # Assuming the Dashboard model is in the same app

class CSVFile(models.Model):
    chart = models.OneToOneField(Chart, on_delete=models.CASCADE, null=False, related_name="csv_file")
    file_path = models.CharField(max_length=255, null=False)  # File path, not null
    uploaded_at = models.DateTimeField(auto_now_add=True)  # Automatically set the time when uploaded

    def __str__(self):
        return f"CSV File for {self.dashboard.title}"
