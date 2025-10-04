# Tech Standard: Docker Containerization

How to containerize APES microservices for deployment.

## Overview

All APES modules (webapp, data, infra services) deploy as Docker containers on AWS ECS Fargate.

## Dockerfile Structure

### Webapp (Node.js/Express)

```dockerfile
# {product}-webapp/Dockerfile
FROM node:20-alpine AS base

WORKDIR /app

# Install dependencies
FROM base AS deps
COPY package*.json ./
RUN npm ci --production=false

# Build application
FROM base AS build
COPY --from=deps /app/node_modules ./node_modules
COPY . .
RUN npm run build

# Production image
FROM base AS runner
ENV NODE_ENV=production

COPY --from=build /app/build ./build
COPY --from=build /app/package*.json ./
COPY --from=build /app/node_modules ./node_modules

EXPOSE 3000
CMD ["npm", "start"]
```

### Data Services (Python/FastAPI)

```dockerfile
# {product}-data/Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY src/ ./src/

EXPOSE 8000
CMD ["uvicorn", "src.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## Multi-Stage Build Benefits

- **Smaller final images**: Only production dependencies included
- **Build caching**: Dependency layer cached separately from code
- **Security**: Build tools not in production image

## Environment Variables

### Required Variables

```bash
# Database connection
DATABASE_URL=postgresql://user:pass@host:5432/dbname

# Environment identifier
NODE_ENV=production
ENVIRONMENT=prod

# Application port
PORT=3000
```

### Loading Secrets

Use AWS Secrets Manager (managed by Terraform):

```dockerfile
# Don't hardcode secrets in Dockerfile
# Secrets loaded at runtime via ECS task definition
```

See: `standards-apes/security/secrets-management.md`

## Health Checks

Add health check endpoints for container orchestration:

### Express.js (Webapp)

```typescript
// src/health.ts
app.get('/health', (req, res) => {
  res.status(200).json({ status: 'healthy' });
});
```

### FastAPI (Data)

```python
# src/api/main.py
@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### Dockerfile Health Check

```dockerfile
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:3000/health || exit 1
```

## Building Images

### Local Development

```bash
# Build webapp
cd {product}-webapp
docker build -t {product}-webapp:dev .

# Build data service
cd {product}-data
docker build -t {product}-data:dev .
```

### CI/CD Pipeline

GitHub Actions builds and pushes to GHCR:

```yaml
# .github/workflows/deploy.yml
- name: Build and push
  run: |
    docker build -t ghcr.io/{github-username}/{product}-webapp:${{ github.sha }} .
    docker push ghcr.io/{github-username}/{product}-webapp:${{ github.sha }}
```

See: `standards-apes/development/container-publishing-checklist.md`

## Image Tags

- **SHA tags**: `ghcr.io/{github-username}/{product}-webapp:a1b2c3d` (deployed to prod)
- **Branch tags**: `ghcr.io/{github-username}/{product}-webapp:main` (latest main)
- **Environment tags**: `ghcr.io/{github-username}/{product}-webapp:prod` (currently deployed)

## .dockerignore

Exclude unnecessary files from build context:

```
# {product}-webapp/.dockerignore
node_modules
.git
.env
.env.local
*.md
.vscode
.idea
coverage
.cache
dist
build
```

```
# {product}-data/.dockerignore
__pycache__
*.pyc
.git
.env
*.md
.vscode
.pytest_cache
.coverage
venv
```

## Logging

### Stdout/Stderr

Containers should log to stdout/stderr (captured by CloudWatch):

```typescript
// Use console.log/console.error (captured automatically)
console.log('Server started on port 3000');
console.error('Database connection failed:', error);
```

```python
# Use print() or logging module (captured automatically)
import logging
logging.info('Server started on port 8000')
logging.error(f'Database connection failed: {error}')
```

### Structured Logging

Use JSON format for better CloudWatch Insights queries:

```typescript
// Webapp structured logging
console.log(JSON.stringify({
  level: 'info',
  message: 'Request processed',
  userId: req.user.id,
  duration: 123
}));
```

```python
# Data service structured logging
import json
print(json.dumps({
    "level": "info",
    "message": "Request processed",
    "user_id": user.id,
    "duration": 0.123
}))
```

## Security Best Practices

1. **Use official base images**: `node:20-alpine`, `python:3.11-slim`
2. **Non-root user**: Run container as non-root user when possible
3. **Minimal image size**: Multi-stage builds, alpine variants
4. **No secrets in images**: Load from AWS Secrets Manager at runtime
5. **Scan for vulnerabilities**: GitHub Advanced Security scans on push

## Local Testing

Test containers before pushing:

```bash
# Run webapp locally
docker run -p 3000:3000 \
  -e DATABASE_URL=$DATABASE_URL \
  -e NODE_ENV=development \
  {product}-webapp:dev

# Run data service locally
docker run -p 8000:8000 \
  -e DATABASE_URL=$DATABASE_URL \
  -e ENVIRONMENT=development \
  {product}-data:dev

# Test health check
curl http://localhost:3000/health
curl http://localhost:8000/health
```

## ECS Task Definition

Terraform creates task definitions referencing built images:

```hcl
# In {product}-infra module
resource "aws_ecs_task_definition" "webapp" {
  family = "{product}-webapp"

  container_definitions = jsonencode([{
    name  = "webapp"
    image = "ghcr.io/{github-username}/{product}-webapp:${var.image_tag}"
    portMappings = [{
      containerPort = 3000
      protocol      = "tcp"
    }]
    healthCheck = {
      command = ["CMD-SHELL", "curl -f http://localhost:3000/health || exit 1"]
      interval = 30
      timeout = 3
      retries = 3
      startPeriod = 5
    }
  }])
}
```

See: `standards-apes/tech/tech-01-terraform.md` and `standards-apes/tech/tech-02-aws.md`

## Troubleshooting

### Container won't start

```bash
# Check logs
docker logs {container_id}

# Inspect stopped container
docker inspect {container_id}

# Run interactively
docker run -it {product}-webapp:dev /bin/sh
```

### Health check failing

```bash
# Exec into running container
docker exec -it {container_id} /bin/sh

# Test health endpoint
curl -v http://localhost:3000/health
```

### Build failures

```bash
# Build without cache
docker build --no-cache -t {product}-webapp:dev .

# Check build context size
du -sh .
cat .dockerignore
```

## References

- Docker multi-stage builds: https://docs.docker.com/build/building/multi-stage/
- Dockerfile best practices: https://docs.docker.com/develop/develop-images/dockerfile_best-practices/
- Container security: https://docs.docker.com/engine/security/
