from django.contrib import admin
from django.urls import path, include
from template.views import dashboard_view

urlpatterns = [
    path('', dashboard_view, name='home'),
    path('admin/', admin.site.urls),
    path('api/notes/', include('notes.urls')),
    path('api/users/', include('users.urls')),
]