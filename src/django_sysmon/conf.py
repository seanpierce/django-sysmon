from django.conf import settings
from django.core.exceptions import ImproperlyConfigured


DEFAULTS = {
    "REFRESH_INTERVAL": 5,
    "HISTORY_DURATION": 300,
    "CPU_INTERVAL": 0.25,
}


def get_config():
    config = {
        **DEFAULTS,
        **getattr(settings, "DJANGO_SYSMON", {}),
    }

    limits = {
        "REFRESH_INTERVAL": (1, 60),
        "HISTORY_DURATION": (60, 3600),
        "CPU_INTERVAL": (0.05, 1.0),
    }

    for name, (minimum, maximum) in limits.items():
        value = config[name]

        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not minimum <= value <= maximum
        ):
            raise ImproperlyConfigured(
                f"DJANGO_SYSMON['{name}'] must be between "
                f"{minimum} and {maximum}."
            )

    return config