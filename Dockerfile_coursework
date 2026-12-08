FROM docker.io/library/python:3.11-slim
WORKDIR /app
COPY calculator.py .
COPY batch_runner.py .
COPY batch_calculator.py .
docker run --rm \
  -v "$(pwd)/data:/input:ro" \
  -v "$(pwd)/results:/output" \
  calculator:v1 \
  /input/normal.csv /output/normal-results.csv
