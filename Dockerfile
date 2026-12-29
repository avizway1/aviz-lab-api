FROM python:3.12.16-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

ARG APP_VERSION=1.0.0
ARG GIT_SHA=local
ENV APP_VERSION=$APP_VERSION GIT_SHA=$GIT_SHA

RUN useradd --no-create-home shop
USER shop

EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "api:app"]
