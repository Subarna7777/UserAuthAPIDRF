from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser

# Create your models here.

#BaseUserManager is a helper class that provides utility methods for creating users and superusers when you make your own user model.

#Custom User Manager
class UserManager(BaseUserManager):
    
    def create_user(self, email, name, tc, password=None, password2=None):
        if not email:
            raise ValueError("User must have an email address")
        
        user = self.model(
            email=self.normalize_email(email), #ensure email are stored in lowercase
            name= name,
            tc=tc
        )
        
        user.set_password(password) #to hash password
        user.save(using=self._db) #save user in databse
        return user
    
    def create_superuser(self, email, name, tc, password=None):
        user = self.create_user(
            email,
            password=password,
            name=name,
            tc=tc
        )
        
        user.is_admin = True  #gives the admin rights
        user.save(using=self._db) 
        return user
    




# AbstractBaseUser is a base class provided by Django to create your own user model (instead of using Django’s default User).

#custom user model
class User(AbstractBaseUser):
    email=models.EmailField(
        verbose_name='Email',
        max_length=255,
        unique=True
    )
    name = models.CharField(max_length=255)
    tc = models.BooleanField()
    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    
    objects = UserManager() #this connects the above UserManager model with User model
    
    
    USERNAME_FIELD = 'email'  # tells Django login will use email instead of username.
    REQUIRED_FIELDS = ['name', 'tc']
    
    
    #Returns user’s email when printed.
    def __str__(self):
        return self.email
    
    
    # has_perm() method in Django uses to check if a user has a specific permission(Such as add,change, delete).
    def has_perm(self, perm, obj=None):
        "Does the user have specific permission?"
        return True
    
    #check if user can access the app or not
    def has_module_perms(self, app_label):
        "Does the user have permissions to view the app 'app_label' ?"
        return True
    
    #ensure the user is_staff = true can log into the admin panel
    @property
    def is_staff(self):
        "Is the user a memeber of staff ?"
        return self.is_admin
