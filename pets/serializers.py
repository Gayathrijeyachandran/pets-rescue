from rest_framework import serializers
from .models import Pet, AdoptionRequest

class PetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pet
        fields = '__all__'

class AdoptionRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdoptionRequest
        fields = ['id', 'pet', 'message', 'status', 'created_at']
        read_only_fields = ['status', 'created_at']
