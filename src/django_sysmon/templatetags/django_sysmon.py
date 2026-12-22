from django import template

from django_sysmon.conf import get_config


register = template.Library()


@register.simple_tag
def sysmon_config():
    config = get_config()
    duration = config["HISTORY_DURATION"]

    if duration % 60 == 0:
        minutes = int(duration / 60)
        label = f"{minutes} minute{'s' if minutes != 1 else ''}"
    else:
        label = f"{duration:g} seconds"

    return {
        **config,
        "history_label": label,
    }