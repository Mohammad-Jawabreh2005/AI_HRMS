
from drf_spectacular.utils import OpenApiRequest, extend_schema
from rest_framework import status
from rest_framework.decorators import api_view, parser_classes
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.response import Response

from ..serializers import ResumeSerializer


@extend_schema(
    request=OpenApiRequest(
        request=ResumeSerializer,
        encoding={
            "file": {
                "contentType": (
                    "application/pdf, "
                    "application/vnd.openxmlformats-officedocument.wordprocessingml.document, "
                    "text/plain"
                ),
            },
        },
    ),
    responses={201: ResumeSerializer},
)
@api_view(["POST"])
@parser_classes([MultiPartParser, FormParser])
def resume_upload(request):
    serializer = ResumeSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()

    return Response(
        serializer.data,
        status=status.HTTP_201_CREATED,
    )
