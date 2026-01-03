FROM python:3.14-slim

# Accept build arguments for pip configuration
ARG PIP_TRUSTED_HOST
ARG PIP_INDEX_URL
ARG PIP_NO_CACHE_DIR

# Set pip environment variables only if provided
ENV PIP_TRUSTED_HOST=${PIP_TRUSTED_HOST} \
    PIP_INDEX_URL=${PIP_INDEX_URL} \
    PIP_NO_CACHE_DIR=${PIP_NO_CACHE_DIR}

# Set working directory
WORKDIR /app

# Copy project files
COPY pyproject.toml .
COPY src/ ./src/

# Install dependencies
RUN pip install .

# Expose port
EXPOSE 4900

# Run the server
CMD ["python", "-m", "src.server"]
