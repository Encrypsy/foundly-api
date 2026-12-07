from django.urls import path

from .views import LocationListAPIView, LocationDetailAPIView

urlpatterns = [
    path('', LocationListAPIView.as_view(), name='location-list'),
    path('<int:pk>/', LocationDetailAPIView.as_view(), name='location-detail')
]
