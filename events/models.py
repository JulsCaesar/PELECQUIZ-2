from django.db import models

class EventRegistration(models.Model):
    full_name = models.CharField(max_length=255)
    email = models.EmailField()
    age = models.IntegerField()
    password = models.CharField(max_length=255)  # ⚠️ See security note below
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name