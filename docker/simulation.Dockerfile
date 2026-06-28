FROM python:3.11-slim

WORKDIR /app

COPY simulation/requirements.txt /app/simulation/requirements.txt
COPY ml/requirements.txt /app/ml/requirements.txt

RUN pip install --no-cache-dir -r /app/simulation/requirements.txt
RUN pip install --no-cache-dir -r /app/ml/requirements.txt

COPY . /app

CMD ["sh", "-c", "python simulation/main.py && python ml/training/pipeline.py"]
