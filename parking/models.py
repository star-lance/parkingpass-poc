from django.db import models
import uuid


class ParkingPass(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False, primary_key=True)
    is_valid = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "parking_passes"

    def __str__(self):
        return f"Pass {self.uuid} - {'Valid' if self.is_valid else 'Invalid'}"
