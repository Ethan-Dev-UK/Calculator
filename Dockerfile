FROM docker.io/library/python:3.11-slim
WORKDIR /app
COPY calculator.py .
COPY batch_runner.py .
COPY batch_calculator.py .
ADD data/mixed.csv .
ADD data/normal.csv .
ADD evidence/results.csv .

ENTRYPOINT ["python", "batch_runner.py"]
