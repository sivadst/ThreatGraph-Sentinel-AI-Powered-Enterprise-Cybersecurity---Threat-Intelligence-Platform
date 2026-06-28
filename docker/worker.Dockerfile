FROM python:3.11-slim

WORKDIR /app

COPY workers/requirements.txt /app/workers/requirements.txt
RUN pip install --no-cache-dir -r /app/workers/requirements.txt

COPY . /app

CMD ["python", "workers/continuous_sim.py"]
