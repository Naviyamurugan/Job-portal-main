from django.urls import path
from .views import save_profile

urlpatterns = [
    path('save-profile/', save_profile),
]