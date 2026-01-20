FROM python:3.9-slim
WORKDIR /app
RUN pip install --no-cache-dir requests numpy prometheus_client
COPY . .
ENV PROMETHEUS_URL=http://prometheus:9090
CMD ["python", "ai_detector.py"]