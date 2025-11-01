from django.db import models

# Create your models here.


class Notes(models.Model):

    title = models.CharField(max_length=1000)
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
