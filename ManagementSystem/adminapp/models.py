from django.conf import settings
from django.db import models




class Notification(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Notification for {self.user.username}"


class Category(models.Model):
    name=models.CharField(max_length=200,blank=True,null=True)

    def __str__(self):
        return self.name



