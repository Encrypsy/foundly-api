from django.urls import path

from .views import ItemReportListAPIView, ItemReportDetailAPIView

urlpatterns = [
    path('', ItemReportListAPIView.as_view(), name='item-list'),
    path('<int:pk>/', ItemReportDetailAPIView.as_view(), name='item-detail')
]
