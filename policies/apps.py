from django.apps import AppConfig
from django.db.models.signals import post_migrate


class PoliciesConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "policies"

    def ready(self):
        from policies.signals import create_default_anon_functions, create_default_data_categories
        post_migrate.connect(create_default_data_categories, sender=self)
        post_migrate.connect(create_default_anon_functions, sender=self)
            