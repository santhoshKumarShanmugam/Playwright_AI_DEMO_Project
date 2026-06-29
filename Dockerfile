FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    wget \
    gnupg \
    apt-transport-https \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Install Playwright browsers
RUN playwright install

# Copy project files
COPY . .

# Create necessary directories
RUN mkdir -p reports logs reports/screenshots

# Set environment variables
ENV HEADLESS=True
ENV BROWSER=chromium

# Run tests
CMD ["pytest", "features/", "-v", "--html=reports/report.html", "--self-contained-html", "--alluredir=reports/allure-results"]
