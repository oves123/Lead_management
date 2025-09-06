from django.urls import path
from . import views

urlpatterns = [
    path('capture/', views.lead_capture, name='lead_capture'),
    path('list/', views.lead_list, name='lead_list'),
]
