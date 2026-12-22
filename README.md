# Django SysMon

A lightweight, real-time system monitoring dashboard for Django, powered by the [SysMon Python API](https://github.com/seanpierce/sysmon).

Django SysMon integrates into the Django administration interface and supports both standard Django admin and Django Unfold.

## Features

- Live CPU, memory and disk utilization
- System uptime
- Rolling CPU and memory performance graphs
- Configurable sampling and refresh intervals
- Automatic light and dark theme adaptation
- Standard Django and Unfold compatibility
- Embeddable dashboard components
- Superuser-only access
- Automatic suspension of polling when the browser tab is hidden
- No database models or migrations
- No additional background services
- No external JavaScript libraries

## Requirements

- Python 3.12 or newer
- Django 6.0.x
- seanpierce-sysmon 0.2.x

Django Unfold is optional.

## Installation

```bash
pip install django-sysmon
```

Add the application to `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    # Existing applications...
    "django_sysmon",
]
```

Update your project's `urls.py`:

```python
from django.contrib import admin
from django.urls import include, path

admin.site.index_template = "django_sysmon/index.html"

urlpatterns = [
    path("admin/sysmon/", include("django_sysmon.urls")),
    path("admin/", admin.site.urls"),
]
```

Visit `/admin/` to view the monitoring dashboard.

For production deployments, run:

```bash
python manage.py collectstatic --noinput
```

## Configuration

All configuration is optional.

```python
DJANGO_SYSMON = {
    "REFRESH_INTERVAL": 5,
    "HISTORY_DURATION": 300,
    "CPU_INTERVAL": 0.25,
}
```

| Setting | Description | Default |
|---|---|---|
| REFRESH_INTERVAL | Delay between metric requests in seconds | 5 |
| HISTORY_DURATION | Graph history duration in seconds | 300 |
| CPU_INTERVAL | CPU sampling duration in seconds | 0.25 |

## Custom Dashboards

Django SysMon can also be embedded into an existing custom admin dashboard.

```django
{% block extrahead %}
    {{ block.super }}
    {% include "django_sysmon/assets.html" %}
{% endblock %}

{% block content %}
    {% include "django_sysmon/panel.html" %}
    {{ block.super }}
{% endblock %}
```

The SysMon URL configuration must still be registered. Only one monitoring panel per page is currently supported.

## Performance

Metrics are collected within the existing Django application process using the SysMon Python API.

No separate monitoring daemon or persistent metrics database is required. Performance history is stored in browser memory and resets when the page is reloaded.

Polling pauses while the dashboard tab is hidden.

## Security

The metrics endpoint is restricted to authenticated, active staff superusers. Metrics responses are not cached.

The dashboard does not expose individual process details or other unnecessary system information.

## Related Projects

- [SysMon](https://github.com/seanpierce/sysmon)
- [SysMon on PyPI](https://pypi.org/project/seanpierce-sysmon/)
- [Django Unfold](https://github.com/unfoldadmin/django-unfold)

## License

MIT