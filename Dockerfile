# Use the official Python 3.11 slim image
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set the working directory
WORKDIR /app

# Install system dependencies (needed for uv and other builds)
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install uv (fast Python package installer)
RUN curl -LsSf https://astral.sh/uv/install.sh | sh
ENV PATH="/root/.local/bin:${PATH}"

# Copy project files
COPY pyproject.toml .
COPY app /app/app
COPY frontend /app/frontend
COPY mcp_server /app/mcp_server

# Install dependencies using uv
RUN uv pip install --system -e .

# Expose port
EXPOSE 8000

# Start FastAPI server
CMD ["python", "-m", "uvicorn", "frontend.main:app", "--host", "0.0.0.0", "--port", "8000"]
