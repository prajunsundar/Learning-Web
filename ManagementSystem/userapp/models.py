from django.db import models
from django.contrib.auth.models import AbstractUser,Group,Permission

class UserProfile(AbstractUser):
    ROLE_CHOICES=[('Instructor','Instructor'),
                  ('Student','Student')]

    user_type=models.CharField(max_length=50,choices=ROLE_CHOICES)
    profile_image=models.ImageField(upload_to='profile image',blank=True,null=True)


    groups = models.ManyToManyField(Group,related_name='userprofile_groups',blank=True)
    user_permissions = models.ManyToManyField(Permission,related_name='userprofile_premissions',blank=True)

    def is_instructor(self):
        return self.user_type == 'Instructor'


    def is_student(self):
        return self.user_type == 'Student'







