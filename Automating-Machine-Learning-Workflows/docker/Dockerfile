FROM python:3.9-slim

RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir \
    pandas==1.5.3 \
    numpy==1.24.3 \
    scikit-learn==1.3.0 \
    joblib==1.3.2

WORKDIR /app

COPY scripts/ /app/scripts/

RUN chmod +x /app/scripts/*.py

ENV PYTHONPATH=/app

CMD ["python3"]
