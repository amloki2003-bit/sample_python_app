from django.urls import path,include
from sampleapp1 import views

urlpatterns = [
    path('v1/',views.v1),
    path('v2/',views.v2)
]