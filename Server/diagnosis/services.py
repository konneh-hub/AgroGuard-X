from django.db.models import Q
from .models import Diagnosis


class DiagnosisService:
    """
    Service layer for diagnosis operations.
    Handles diagnosis creation, retrieval, filtering, and deletion.
    Encapsulates AI model integration and recommendation logic.
    """

    @staticmethod
    def get_user_diagnoses(user):
        """
        Retrieve all diagnoses for farms owned by the user.
        
        Args:
            user: User instance
            
        Returns:
            QuerySet of Diagnosis objects ordered by creation date
        """
        return Diagnosis.objects.filter(farm__owner=user)

    @staticmethod
    def get_farm_diagnoses(farm):
        """
        Retrieve all diagnoses for a specific farm.
        
        Args:
            farm: Farm instance
            
        Returns:
            QuerySet of Diagnosis objects for the farm
        """
        return Diagnosis.objects.filter(farm=farm)

    @staticmethod
    def get_diagnoses_by_severity(user, severity):
        """
        Retrieve diagnoses for user's farms filtered by severity level.
        
        Args:
            user: User instance
            severity: Severity choice string (low, medium, high, critical)
            
        Returns:
            QuerySet of Diagnosis objects
        """
        return Diagnosis.objects.filter(farm__owner=user, severity=severity)

    @staticmethod
    def get_critical_diagnoses(user):
        """
        Retrieve critical severity diagnoses for user's farms.
        Alert-level diagnoses requiring immediate attention.
        
        Args:
            user: User instance
            
        Returns:
            QuerySet of critical Diagnosis objects
        """
        return Diagnosis.objects.filter(
            farm__owner=user, 
            severity='critical'
        )

    @staticmethod
    def search_diagnoses(user, query):
        """
        Search diagnoses by disease name or farm name.
        
        Args:
            user: User instance
            query: Search string
            
        Returns:
            QuerySet of matching Diagnosis objects
        """
        if not query:
            return Diagnosis.objects.filter(farm__owner=user)
        
        return Diagnosis.objects.filter(
            Q(farm__owner=user) &
            (Q(disease_name__icontains=query) |
             Q(farm__farm_name__icontains=query))
        )

    @staticmethod
    def create_diagnosis(**data):
        """
        Create a new diagnosis record.
        
        Args:
            **data: Diagnosis field data (farm, image, disease_name, etc.)
            
        Returns:
            Created Diagnosis instance
        """
        return Diagnosis.objects.create(**data)

    @staticmethod
    def update_diagnosis(diagnosis, **data):
        """
        Update an existing diagnosis record.
        Note: Image, disease_name, and confidence_score typically should
        not be edited after creation. Only recommendation can be updated.
        
        Args:
            diagnosis: Diagnosis instance
            **data: Fields to update
            
        Returns:
            Updated Diagnosis instance
        """
        for key, value in data.items():
            setattr(diagnosis, key, value)
        diagnosis.save()
        return diagnosis

    @staticmethod
    def delete_diagnosis(diagnosis):
        """
        Delete a diagnosis record.
        
        Args:
            diagnosis: Diagnosis instance
        """
        diagnosis.delete()

    @staticmethod
    def generate_recommendation(disease_name, severity, confidence_score):
        """
        Generate treatment recommendation based on disease and severity.
        This is a template method - could be replaced with AI model integration.
        
        Args:
            disease_name: Name of identified disease
            severity: Severity level
            confidence_score: Model confidence (0-1)
            
        Returns:
            Recommendation text string
        """
        # Disease-specific recommendations (would come from AI/knowledge base)
        disease_recommendations = {
            'Early Blight': 'Apply copper fungicide. Remove affected leaves. Improve air circulation.',
            'Late Blight': 'Apply mancozeb or chlorothalonil. Reduce humidity. Remove infected plants.',
            'Powdery Mildew': 'Apply sulfur-based fungicide. Improve spacing. Increase air flow.',
            'Leaf Spot': 'Remove affected leaves. Apply fungicide. Avoid overhead watering.',
            'Rust': 'Apply copper fungicide. Remove spores. Improve drainage.',
        }
        
        base_recommendation = disease_recommendations.get(
            disease_name, 
            f'Monitor {disease_name} progression. Consult local extension office.'
        )
        
        # Adjust recommendation based on confidence and severity
        confidence_note = ""
        if confidence_score < 0.7:
            confidence_note = " (Low confidence - visual inspection recommended)"
        
        severity_urgency = {
            'low': '',
            'medium': ' Implement control measures within 1-2 weeks.',
            'high': ' Implement control measures immediately.',
            'critical': ' URGENT: Implement control measures immediately to prevent spread.',
        }
        
        return base_recommendation + severity_urgency.get(severity, '') + confidence_note
