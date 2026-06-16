# syntax=docker/dockerfile:1
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies if needed (none identified yet, but slim is better)
# RUN apt-get update && apt-get install -y --no-install-recommends gcc && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

# Use BuildKit cache mount to speed up pip installations
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install -r requirements.txt

COPY . .

# Expose the port the app runs on
EXPOSE 8000

# Fixed CMD to use uvicorn and match the project structure
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]