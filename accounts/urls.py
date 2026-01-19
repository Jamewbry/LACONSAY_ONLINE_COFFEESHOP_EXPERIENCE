from django.urls import path
from .views import SigUp

urlpatterns = [
    path('signup/', SigUp.as_view(), name='signup'),
]