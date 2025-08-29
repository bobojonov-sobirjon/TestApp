from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    specialization = models.CharField(max_length=100, blank=True, null=True)
    
    class Meta:
        db_table = 'users'
    
    @property
    def role(self):
        if self.is_superuser:
            return 'admin'
        elif self.groups.filter(name='worker').exists():
            return 'worker'
        elif self.groups.filter(name='client').exists():
            return 'client'
        return 'client'
    
    @property
    def is_worker(self):
        return self.groups.filter(name='worker').exists()
    
    @property
    def is_client(self):
        return self.groups.filter(name='client').exists()
    
    @property
    def is_admin(self):
        return self.is_superuser
