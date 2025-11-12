FROM python:3.9-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    curl \
    jq \
    nmap \
    iputils-ping \
    net-tools \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy the project files
COPY . /app

# Install Python dependencies
RUN pip3 install --no-cache-dir -r requirements.txt

# Create necessary directories
RUN mkdir -p /app/logs /app/reports /app/static/logs/reports

# Expose necessary ports
EXPOSE 5000

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV DEPLOYMENT_MODE=production

# Start the Flask server
CMD ["python3", "web/gui_server.py"]
