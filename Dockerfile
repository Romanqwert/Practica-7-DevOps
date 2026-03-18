FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy requirements and install them
COPY src/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY src/ .

# Expose port and define runtime command
EXPOSE 5000
CMD ["python", "app.py"]
