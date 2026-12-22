# Base image with Python 3.11
FROM python:3.11-slim

# Working directory inside the container
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements-app.txt .
RUN pip install --no-cache-dir -r requirements-app.txt

# Copy the app and the model
COPY app.py .
COPY model.pkl .

# Port the app listens on
EXPOSE 5000

# Command run when the container starts
CMD ["python", "app.py"]