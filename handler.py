import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "sistema.settings")

from django.core.asgi import get_asgi_application  # noqa: E402
from mangum import Mangum  # noqa: E402

# Initialize Django
django_app = get_asgi_application()

# Wrap the ASGI app with Mangum so it can run on Lambda behind API Gateway
handler = Mangum(django_app)
