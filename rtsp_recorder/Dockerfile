# Use a lightweight Python image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy code
COPY app/ ./app/
COPY requirements.txt .

# Install ffmpeg + Python dependencies
RUN apt update && apt install -y ffmpeg && \
    pip install --no-cache-dir -r requirements.txt

# Create output directory
RUN mkdir /output

# Expose port for FastAPI
EXPOSE 8000

# Run FastAPI server
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]