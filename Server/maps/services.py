from django.db.models import Count, Max, Q
from diagnosis.models import Diagnosis


class MapsService:
    @staticmethod
    def get_disease_distribution(user):
        diagnoses = Diagnosis.objects.select_related('farm')
        if not getattr(user, 'is_staff', False) and getattr(user, 'role', None) != 'admin':
            diagnoses = diagnoses.filter(farm__owner=user)

        rows = diagnoses.values('farm__district', 'disease_name').annotate(
            case_count=Count('id'),
            latest_case=Max('created_at')
        )

        distribution = {}
        for row in rows:
            district = row['farm__district'] or 'Unknown'
            if district not in distribution:
                distribution[district] = {
                    'district': district,
                    'disease_counts': [],
                    'total_cases': 0,
                }
            distribution[district]['disease_counts'].append({
                'disease_name': row['disease_name'],
                'case_count': row['case_count'],
                'latest_case': row['latest_case'],
            })
            distribution[district]['total_cases'] += row['case_count']

        return sorted(distribution.values(), key=lambda item: item['total_cases'], reverse=True)

    @staticmethod
    def get_outbreaks(user):
        diagnoses = Diagnosis.objects.select_related('farm')
        if not getattr(user, 'is_staff', False) and getattr(user, 'role', None) != 'admin':
            diagnoses = diagnoses.filter(farm__owner=user)

        rows = diagnoses.values('farm__district').annotate(
            total_cases=Count('id'),
            critical_cases=Count('id', filter=Q(severity='critical')),
            latest_outbreak=Max('created_at')
        )

        outbreaks = []
        for row in rows:
            district = row['farm__district'] or 'Unknown'
            outbreaks.append({
                'district': district,
                'total_cases': row['total_cases'],
                'critical_cases': row['critical_cases'],
                'latest_outbreak': row['latest_outbreak'],
                'risk_level': 'high' if row['critical_cases'] >= 3 or row['total_cases'] >= 10 else 'medium' if row['total_cases'] >= 3 else 'low',
            })

        return sorted(outbreaks, key=lambda item: (item['risk_level'], item['total_cases']), reverse=True)
