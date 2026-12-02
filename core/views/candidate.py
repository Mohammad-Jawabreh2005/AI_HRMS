
from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from ..serializers import CandidateSerializer


@extend_schema(
    request=CandidateSerializer,
    responses={201: CandidateSerializer},
)
@api_view(["POST"])
def candidate_create(request):
    serializer = CandidateSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()

    return Response(
        serializer.data,
        status=status.HTTP_201_CREATED,
    )
