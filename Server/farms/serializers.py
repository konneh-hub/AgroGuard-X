from rest_framework import serializers
from .models import Farm


class FarmSerializer(serializers.ModelSerializer):
    owner_email = serializers.StringRelatedField(source='owner.email', read_only=True)

    class Meta:
        model = Farm
        fields = (
            'id', 'owner', 'owner_email', 'farm_name', 'crop_type', 'farm_size',
            'district', 'chiefdom', 'latitude', 'longitude', 'planting_date', 'status',
            'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'owner', 'owner_email', 'created_at', 'updated_at')


class FarmCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Farm
        fields = (
            'farm_name', 'crop_type', 'farm_size', 'district', 'chiefdom',
            'latitude', 'longitude', 'planting_date', 'status'
        )
