FROM python:3.11-slim
WORKDIR /app

COPY reqirements.txt .
RUN pip install --no-cache-dir -r reqirements.txt

COPY server.py .

EXPOSE 5000
CMD ["python", "server.py"]