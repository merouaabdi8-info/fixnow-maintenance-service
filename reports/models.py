from django.db import models


class FaultReport(models.Model):
    CATEGORY_CHOICES = [
        ("water", "Water"),
        ("electricity", "Electricity"),
        ("elevator", "Elevator"),
        ("other", "Other"),
    ]

    STATUS_CHOICES = [
        ("Submitted", "Submitted"),
        ("Verified", "Verified"),
        ("Forwarded", "Forwarded"),
        ("Assigned", "Assigned"),
        ("Needs More Info", "Needs More Info"),
        ("In Progress", "In Progress"),
        ("Resolved", "Resolved"),
        ("Rejected", "Rejected"),
    ]

    PRIORITY_CHOICES = [
        ("LOW", "Low"),
        ("MEDIUM", "Medium"),
        ("HIGH", "High"),
        ("URGENT", "Urgent"),
    ]

    # CHANGED: users live in accounts_service (PC 1), so we keep only their id.
    student_id = models.IntegerField(db_index=True)

    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default="other")
    location = models.CharField(max_length=255)
    photo = models.ImageField(upload_to="reports/", blank=True, null=True)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="Submitted")
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {self.status}"
