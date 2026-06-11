from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.contrib.auth import get_user_model

from administration.models import AuditLog
from farms.models import Farm
from diagnosis.models import Diagnosis
from forecasting.models import YieldForecast
from financial.models import FinancialScore

User = get_user_model()


def _log(instance, action, user=None, changes=None):
    try:
        AuditLog.objects.create(
            user=user,
            action=action,
            model_name=instance.__class__.__name__,
            object_id=str(getattr(instance, 'id', '')),
            changes=changes or {},
        )
    except Exception:
        # Never crash the app due to audit logging
        pass


@receiver(post_save, sender=User)
def user_saved(sender, instance, created, **kwargs):
    _log(instance, 'created' if created else 'updated', user=instance)


@receiver(post_delete, sender=User)
def user_deleted(sender, instance, **kwargs):
    _log(instance, 'deleted', user=None)


# Farm
@receiver(post_save, sender=Farm)
def farm_saved(sender, instance, created, **kwargs):
    _log(instance, 'created' if created else 'updated', user=getattr(instance, 'owner', None))


@receiver(post_delete, sender=Farm)
def farm_deleted(sender, instance, **kwargs):
    _log(instance, 'deleted', user=getattr(instance, 'owner', None))


# Diagnosis
@receiver(post_save, sender=Diagnosis)
def diagnosis_saved(sender, instance, created, **kwargs):
    _log(instance, 'created' if created else 'updated', user=getattr(instance, 'farm', None) and getattr(instance.farm, 'owner', None))


@receiver(post_delete, sender=Diagnosis)
def diagnosis_deleted(sender, instance, **kwargs):
    _log(instance, 'deleted', user=getattr(instance, 'farm', None) and getattr(instance.farm, 'owner', None))


# YieldForecast
@receiver(post_save, sender=YieldForecast)
def forecast_saved(sender, instance, created, **kwargs):
    _log(instance, 'created' if created else 'updated', user=getattr(instance, 'farm', None) and getattr(instance.farm, 'owner', None))


@receiver(post_delete, sender=YieldForecast)
def forecast_deleted(sender, instance, **kwargs):
    _log(instance, 'deleted', user=getattr(instance, 'farm', None) and getattr(instance.farm, 'owner', None))


# FinancialScore
@receiver(post_save, sender=FinancialScore)
def financial_saved(sender, instance, created, **kwargs):
    _log(instance, 'created' if created else 'updated', user=getattr(instance, 'farm', None) and getattr(instance.farm, 'owner', None))


@receiver(post_delete, sender=FinancialScore)
def financial_deleted(sender, instance, **kwargs):
    _log(instance, 'deleted', user=getattr(instance, 'farm', None) and getattr(instance.farm, 'owner', None))
