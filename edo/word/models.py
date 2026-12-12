from django.db import models

from user.models import CustomUser


class Word(models.Model):
    filename = models.CharField(max_length=50, blank=True)
    user_id = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    file = models.FileField(upload_to='word/word_uploads/')
    upload_at = models.DateTimeField(auto_now=True)
    length = models.IntegerField(blank=True)



