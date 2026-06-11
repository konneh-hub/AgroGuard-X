from django.db.models import Q
from .models import Farm


class FarmService:
    @staticmethod
    def get_user_farms(user):
        return Farm.objects.filter(owner=user)

    @staticmethod
    def search_farms(user, query):
        if not query:
            return Farm.objects.filter(owner=user)
        return Farm.objects.filter(
            Q(owner=user) &
            (Q(farm_name__icontains=query) |
             Q(district__icontains=query) |
             Q(crop_type__icontains=query))
        )

    @staticmethod
    def get_farms_by_district(district):
        return Farm.objects.filter(district=district)

    @staticmethod
    def get_active_farms():
        return Farm.objects.filter(status=Farm.ACTIVE)

    @staticmethod
    def create_farm(**data):
        return Farm.objects.create(**data)

    @staticmethod
    def update_farm(farm, **data):
        for key, value in data.items():
            setattr(farm, key, value)
        farm.save()
        return farm

    @staticmethod
    def delete_farm(farm):
        farm.delete()
