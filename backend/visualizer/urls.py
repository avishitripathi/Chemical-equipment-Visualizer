from django.urls import path
from .views import UploadCSVView, Last5DatasetsView, SummaryView

urlpatterns = [
    path('upload-csv/', UploadCSVView.as_view(), name='upload-csv'),
    path('last5-datasets/', Last5DatasetsView.as_view(), name='last5-datasets'),
    path('summary/', SummaryView.as_view(), name='summary'),
]