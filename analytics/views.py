from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .serializers import RecommendationRequestSerializer
from .utils import recommend_plan
from drf_spectacular.utils import extend_schema

@extend_schema(tags=["Analytics"], description="Get recommended plan for a user based on usage.")
class PlanRecommendationView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = RecommendationRequestSerializer(data=request.data)
        if serializer.is_valid():
            features = serializer.validated_data
            recommended_plan = recommend_plan(features)
            return Response({"recommended_plan": recommended_plan}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
