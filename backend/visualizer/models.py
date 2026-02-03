from django.db import models

from django.db import models

class EquipmentDataset(models.Model):
    uploaded_at = models.DateTimeField(auto_now_add=True)
    file_name = models.CharField(max_length=255)
    summary = models.JSONField()  # store summary stats
    csv_data = models.TextField()  # optional: full CSV as text

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"{self.file_name} ({self.uploaded_at.date()})"
