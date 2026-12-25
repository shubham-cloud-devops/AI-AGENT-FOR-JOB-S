
from rest_framework import generics, filters
from .models import Job
from .serializers import JobSerializer


class JobListAPIView(generics.ListAPIView):
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = [
        "title",
        "company",
        "location",
        "description",
        "job_type",
    ]


class JobDetailAPIView(generics.RetrieveAPIView):
    queryset = Job.objects.all()
    serializer_class = JobSerializer

