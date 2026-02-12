FROM python:3.10.8-slim


ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app


RUN apt-get update && apt-get install -y \
    wget \
    && rm -rf /var/lib/apt/lists/*


COPY req.txt .
RUN pip install --no-cache-dir -r req.txt


COPY . .

CMD ["python", "main.py"]