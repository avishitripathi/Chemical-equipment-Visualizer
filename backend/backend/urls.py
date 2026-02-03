from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('visualizer.urls')),  # <- visualizer app ke URLs include kar rahe
]
