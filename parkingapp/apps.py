from django.apps import AppConfig


class ParkingappConfig(AppConfig):
    name = 'parkingapp'
    def ready(self):
        # Ensure role Groups exist. Wrapped in try/except to avoid issues during migrations.
        try:
            from django.contrib.auth.models import Group
            for role in ('section_manager', 'parking_attendant', 'system_admin'):
                Group.objects.get_or_create(name=role)
        except Exception:
            pass
