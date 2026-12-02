
from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from ..serializers import JobPositionSerializer


@extend_schema(
    request=JobPositionSerializer,
    responses={201: JobPositionSerializer},
)
@api_view(["POST"])
def job_position_create(request):
    serializer = JobPositionSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()

    return Response(
        serializer.data,
        status=status.HTTP_201_CREATED,
    )
