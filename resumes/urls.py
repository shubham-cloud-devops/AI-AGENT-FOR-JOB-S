
from django.urls import path
from .views import ResumeListCreateAPIView

urlpatterns = [
    path("", ResumeListCreateAPIView.as_view(), name="resume-list-create"),
]

