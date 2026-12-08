FROM python:3.12-slim
WORKDIR /app
COPY gsb ./gsb
COPY data ./data
COPY web ./web
COPY server.py .
COPY requirements-ai.txt .
ARG ENABLE_BEDROCK=0
RUN if [ "$ENABLE_BEDROCK" = "1" ]; then pip install --no-cache-dir "boto3>=1.35,<2"; fi
RUN useradd --system --uid 10001 sandbox
RUN mkdir /app/runtime && chown 10001 /app/runtime
USER 10001
ENV PORT=8080 PYTHONDONTWRITEBYTECODE=1
EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=3s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health',timeout=2)"
CMD ["python","server.py"]
