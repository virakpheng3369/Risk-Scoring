from django.db import models


class Branch(models.Model):
    """Bank branch model"""
    id = models.CharField(max_length=10, primary_key=True)
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    opened_date = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=[('Active', 'Active'), ('Inactive', 'Inactive')],
        default='Active'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Branches'

    def __str__(self):
        return f"{self.name} ({self.id})"
