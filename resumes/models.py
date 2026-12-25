from django.db import models


class Resume(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    file = models.FileField(upload_to="resumes/")
    extracted_text = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"

    class Meta:
        ordering = ["-uploaded_at"]
