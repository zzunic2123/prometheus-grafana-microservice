FROM python:3.10-slim

WORKDIR /app

# Copy requirements from root folder into container
COPY requirements.txt /app/requirements.txt

RUN pip install --no-cache-dir -r requirements.txt

# Copy microservice code from app folder in build context
COPY app/app.py /app/app.py

EXPOSE 5000

CMD ["python", "app.py"]
