from rest_framework import serializers
from .models import Diagnosis


class DiagnosisSerializer(serializers.ModelSerializer):
    """
    Full serializer for reading diagnosis records.
    Includes all fields and nested farm information.
    """
    farm_name = serializers.CharField(source='farm.farm_name', read_only=True)
    farm_id = serializers.IntegerField(source='farm.id', read_only=True)

    class Meta:
        model = Diagnosis
        fields = [
            'id', 'farm', 'farm_id', 'farm_name', 'image', 'disease_name',
            'confidence_score', 'severity', 'recommendation', 'ai_model_used',
            'created_at'
        ]
        read_only_fields = ['id', 'created_at', 'ai_model_used']


class DiagnosisCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating/uploading diagnosis records.
    Writes disease_name, confidence_score, severity, and recommendation
    from AI analysis output.
    """
    class Meta:
        model = Diagnosis
        fields = [
            'farm', 'image', 'disease_name', 'confidence_score',
            'severity', 'recommendation', 'ai_model_used'
        ]

    def validate_image(self, image):
        from django.conf import settings
        from rest_framework.exceptions import ValidationError
        # size check
        max_size = getattr(settings, 'DATA_UPLOAD_MAX_MEMORY_SIZE', 10485760)
        if hasattr(image, 'size') and image.size and image.size > max_size:
            raise ValidationError(f'Image size exceeds limit of {max_size} bytes')

        # extension check
        name = getattr(image, 'name', '') or ''
        allowed_ext = ('.jpg', '.jpeg', '.png')
        if not any(name.lower().endswith(ext) for ext in allowed_ext):
            raise ValidationError('Unsupported image type. Allowed: jpg, jpeg, png')

        return image


class DiagnosisListSerializer(serializers.ModelSerializer):
    """
    Lightweight serializer for listing diagnoses without image data.
    Used for history endpoints to improve performance.
    """
    farm_name = serializers.CharField(source='farm.farm_name', read_only=True)

    class Meta:
        model = Diagnosis
        fields = [
            'id', 'farm', 'farm_name', 'disease_name', 'confidence_score',
            'severity', 'ai_model_used', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']
