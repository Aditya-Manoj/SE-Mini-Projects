FROM python:3.10-slim

WORKDIR /app
COPY flask-app . 
RUN pip install --no-cache-dir -r requirements.txt

CMD ["python3", "app.py"]