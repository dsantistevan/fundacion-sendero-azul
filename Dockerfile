# Imagen Lambda Python 3.12 en ARM64 (más barato y rápido)
FROM public.ecr.aws/lambda/python:3.12-arm64

# Lambda Web Adapter (extensión)
COPY --from=public.ecr.aws/awsguru/aws-lambda-adapter:0.9.1 /lambda-adapter /opt/extensions/lambda-adapter

RUN chmod +x /opt/extensions/lambda-adapter
RUN dnf install -y gcc mariadb-connector-c-devel python3-devel && dnf clean all

# Dependencias Python
WORKDIR /var/task
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el proyecto Django
COPY . /var/task/
WORKDIR /var/task/

# Variables base para Django
ENV DJANGO_SETTINGS_MODULE=sistema.settings
ENV PORT=8000

# Comando web (Gunicorn WSGI de Django)
CMD ["gunicorn", "-w", "3", "-b", "0.0.0.0:8000", "sistema.wsgi:application"]
