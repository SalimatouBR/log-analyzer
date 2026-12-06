FROM python:3.15-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ src/
COPY data/ data/

ENV PYTHONPATH=/app/src

ENTRYPOINT ["python", "-m", "log_analyzer"]
CMD ["data/sample.log"]
