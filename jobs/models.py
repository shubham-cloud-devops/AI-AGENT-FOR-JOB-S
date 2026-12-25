
from django.db import models


class Job(models.Model):
    JOB_TYPES = [
        ("Full-time", "Full-time"),
        ("Part-time", "Part-time"),
        ("Internship", "Internship"),
        ("Remote", "Remote"),
        ("Contract", "Contract"),
    ]

    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    description = models.TextField()
    requirements = models.TextField(blank=True)
    salary = models.CharField(max_length=100, blank=True)
    job_type = models.CharField(
        max_length=50,
        choices=JOB_TYPES,
        default="Full-time"
    )
    experience = models.CharField(max_length=100, blank=True)
    apply_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.company}"

    class Meta:
        ordering = ["-created_at"]

