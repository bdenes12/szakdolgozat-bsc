from policies.models import AnonFunction, DataCategory

from policies.anon_functions import ANON_FUNCTIONS


def create_default_data_categories(sender, **kwargs):
    if sender.name == "policies":
        DataCategory.objects.get_or_create(
            name="DIRECT_IDENTIFIER",
            defaults={
                "description": "Közvetlen azonosító",
                "maximum_overlap": 0,
            },
        )

        DataCategory.objects.get_or_create(
            name="QUASI_IDENTIFIER",
            defaults={
                "description": "Kvázi azonosító",
                "maximum_overlap": 10,
            },
        )
        DataCategory.objects.get_or_create(
            name="SENSITIVE",
            defaults={
                "description": "Érzékeny azonosító",
                "maximum_overlap": 30,
            },
        )
        DataCategory.objects.get_or_create(
            name="TECHNICAL",
            defaults={
                "description": "Technikai azonosító",
                "maximum_overlap": 100,
            },
        )


def create_default_anon_functions(sender, **kwargs):
    if sender.name == "policies":
        for key, spec in ANON_FUNCTIONS.items():
            AnonFunction.objects.get_or_create(
                name=key,
                defaults={
                    "function": spec["anon_function"],
                    "is_column_name_parameter": spec["is_column_name_parameter"],
                    "description": spec["description"],
                },
            )
