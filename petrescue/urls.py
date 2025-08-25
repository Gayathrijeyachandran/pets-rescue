from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('pets.urls')),   # connects pets app
    path('api/', include('users.urls')),  # Add this
]
