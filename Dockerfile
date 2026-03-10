# ---- Stage 1: build the upstream mem0 server image from your cloned repo (without modifying it)
FROM python:3.12-slim AS upstream

WORKDIR /app

# Install OS deps needed for runtime (libpq avoids psycopg "libpq not found" if you ever drop binary)
RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq5 \
  && rm -rf /var/lib/apt/lists/*

# Copy only the upstream server folder from your local clone into the build context
# (This file path is relative to the *build context* set in docker-compose, see below)
COPY mem0/server/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY mem0/server/ /app/

# ---- Stage 2: your final image with extra deps added
FROM upstream

# Add your extras needed for pgvector + neo4j graph
RUN pip install --no-cache-dir "psycopg[binary,pool]" "mem0ai[graph]" langchain-neo4j neo4j

EXPOSE 8000
ENV PYTHONUNBUFFERED=1

# Important: no --reload in containers
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]