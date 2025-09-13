from rest_framework import serializers

class RecommendationRequestSerializer(serializers.Serializer):
    usage = serializers.FloatField()
    duration = serializers.IntegerField()
