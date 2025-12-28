from django.urls import path
from .views import receive_model, send_global_model, index

urlpatterns = [
    path('', index),
    path('upload/', receive_model),
    path('global/', send_global_model),
]
