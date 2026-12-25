from rest_framework import generics, status
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response

from .models import Resume
from .serializers import ResumeSerializer
from .services import extract_resume_text


class ResumeListCreateAPIView(generics.ListCreateAPIView):
    queryset = Resume.objects.all()
    serializer_class = ResumeSerializer

    def get_permissions(self):
        if self.request.method == "POST":
            return [AllowAny()]
        return [IsAdminUser()]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        resume_file = serializer.validated_data["file"]

        try:
            extracted_text = extract_resume_text(resume_file)
        except ValueError as error:
            return Response(
                {"error": str(error)},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Exception:
            return Response(
                {"error": "Unable to read this resume file."},
                status=status.HTTP_400_BAD_REQUEST
            )

        resume = serializer.save(extracted_text=extracted_text)

        return Response(
            {
                "message": "Resume uploaded and text extracted successfully.",
                "resume": self.get_serializer(resume).data,
                "extracted_text": extracted_text,
            },
            status=status.HTTP_201_CREATED
        )
