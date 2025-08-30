from django.conf import settings
from django.db import models
from django.utils import timezone

# Create your models here.


User = settings.AUTH_USER_MODEL # -> "auth.user"



# def set_my_default_value():
#     return timezone.now()

#ORM
class Document(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255, null=True, blank=True)
    content = models.TextField(blank=True, null=True)
    active = models.BooleanField(default= True)
    active_at = models.DateTimeField(auto_now_add=False, auto_now=False, default= timezone.now)# db auto updates this field when it's created
    created_at = models.DateTimeField(auto_now_add=True)# db auto updates this field when it's created
    updated_at = models.DateTimeField(auto_now = True) # db auto update this field to when it's updates

    
