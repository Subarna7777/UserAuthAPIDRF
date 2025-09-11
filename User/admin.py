from django.contrib import admin
from User.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin


   # UserAdmin` is Django’s default admin class for the built-in User model.  
   # When working with a custom user model, we extend `BaseUserAdmin` to customize the admin interface according to our model’s fields and requirements.
   
class UserModelAdmin(BaseUserAdmin):
    
    #controls the columns shown in the list view in user table 
    list_display = ('id', 'email', 'name', 'tc', 'is_admin')
    
    #let's admin quickly filter by name or is_admin
    list_filter = ('name', 'is_admin')
    
    # Define how field are grouped and displayed on the use edit page in admin panel
    fieldsets = (
        ('User Credentials', {'fields' : ('email', 'password',)}),
        ('Personal info', {'fields': ('name', 'tc',)}),
        ('Permissions', {'fields': ('is_admin',)}),
    ) 
    
    
    #Define the forms looks when adding a new user in admin panel
    add_fieldsets = (
        (None, {
            'classes' : ('wide',), # makes the form look nicer stretch fields
            'fields' : ('email', 'name', 'tc', 'password1', 'password2') # fields shows in forms
        }),
    )
    
    
    search_fields = ('email',) # search by email
    ordering = ('email', 'id') # sort by email first , then by id
    filter_horizontal = ()
    

admin.site.register(User, UserModelAdmin) # display the UserModelAdmin in admin panel