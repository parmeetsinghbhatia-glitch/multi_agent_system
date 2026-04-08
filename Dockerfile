FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Expose the API port
EXPOSE 8080

# Run the FastAPI server
# Note: Google Cloud Run defaults to port 8080.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
