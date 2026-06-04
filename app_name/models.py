from django.db import models


class FloodArea(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=200, blank=True)
    risk_level = models.CharField(max_length=50, blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Alert(models.Model):
    title = models.CharField(max_length=200)
    message = models.TextField()
    area = models.ForeignKey(
        FloodArea,
        on_delete=models.CASCADE,
        related_name='alerts',
        null=True,
        blank=True,
    )
    severity = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class SafetyTip(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()

    def __str__(self):
        return self.title


class EmergencyContact(models.Model):
    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=30)
    organization = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name
