"""
URL patterns for the converter app.
"""
from django.urls import path
from .views import ConvertToXMLView

urlpatterns = [
    path('convert/', ConvertToXMLView.as_view(), name='convert_to_xml'),
]