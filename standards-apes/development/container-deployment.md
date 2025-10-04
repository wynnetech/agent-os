# Container Deployment Guide

## Overview
This guide provides webapp and data teams with the process for building and deploying container images to GitHub Container Registry (GHCR) for use by the {Product} infrastructure.

## Container Registry Strategy

### Repository Structure
- **Web Application**: `ghcr.io/{github-username}/{product}-webapp:latest`
- **Data Retrieval**: `ghcr.io/{github-username}/{product}-data/retrieval:latest`
- **Data Computation**: `ghcr.io/{github-username}/{product}-data/computation:latest`

### Team Responsibilities
- **Webapp Team**: Build and push `{product}-webapp` images
- **Data Team**: Build and push `{product}-data/retrieval` and `{product}-data/computation` images
- **Infrastructure Team**: Pull and deploy images via ECS

## GitHub Container Registry Setup

### 1. Personal Access Token (PAT) Setup
Each team member needs a GitHub PAT with `write:packages` permission:

1. Go to GitHub Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token with these scopes:
   - `write:packages` (allows pushing to GHCR)
   - `read:packages` (allows pulling from GHCR)
3. Save token securely - you'll need it for authentication

### 2. Docker Login
```bash
# Login to GitHub Container Registry
echo $GITHUB_PAT | docker login ghcr.io -u USERNAME --password-stdin
```

## Build and Push Process

### Webapp Team Process
```bash
# In {product}-webapp repository
cd {product}-webapp

# Build the image
docker build -t ghcr.io/{github-username}/{product}-webapp:latest .

# Tag with commit SHA for versioning
docker tag ghcr.io/{github-username}/{product}-webapp:latest ghcr.io/{github-username}/{product}-webapp:$(git rev-parse --short HEAD)

# Push both tags
docker push ghcr.io/{github-username}/{product}-webapp:latest
docker push ghcr.io/{github-username}/{product}-webapp:$(git rev-parse --short HEAD)
```

### Data Team Process

#### Retrieval Service
```bash
# In {product}-data repository
cd {product}-data

# Build retrieval image
docker build -f Dockerfile.retrieval -t ghcr.io/{github-username}/{product}-data/retrieval:latest .

# Tag with commit SHA
docker tag ghcr.io/{github-username}/{product}-data/retrieval:latest ghcr.io/{github-username}/{product}-data/retrieval:$(git rev-parse --short HEAD)

# Push both tags
docker push ghcr.io/{github-username}/{product}-data/retrieval:latest
docker push ghcr.io/{github-username}/{product}-data/retrieval:$(git rev-parse --short HEAD)
```

#### Computation Service
```bash
# Build computation image
docker build -f Dockerfile.computation -t ghcr.io/{github-username}/{product}-data/computation:latest .

# Tag with commit SHA
docker tag ghcr.io/{github-username}/{product}-data/computation:latest ghcr.io/{github-username}/{product}-data/computation:$(git rev-parse --short HEAD)

# Push both tags
docker push ghcr.io/{github-username}/{product}-data/computation:latest
docker push ghcr.io/{github-username}/{product}-data/computation:$(git rev-parse --short HEAD)
```

## GitHub Actions Integration

### Automated Build and Push
Add this workflow to your repository's `.github/workflows/docker-build.yml`:

```yaml
name: Build and Push Container Image

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

env:
  REGISTRY: ghcr.io
  IMAGE_NAME: ${{ github.repository }}

jobs:
  build-and-push:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      packages: write

    steps:
    - name: Checkout repository
      uses: actions/checkout@v4

    - name: Log in to Container Registry
      uses: docker/login-action@v3
      with:
        registry: ${{ env.REGISTRY }}
        username: ${{ github.actor }}
        password: ${{ secrets.GITHUB_TOKEN }}

    - name: Extract metadata
      id: meta
      uses: docker/metadata-action@v5
      with:
        images: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}
        tags: |
          type=ref,event=branch
          type=ref,event=pr
          type=sha
          type=raw,value=latest,enable={{is_default_branch}}

    - name: Build and push Docker image
      uses: docker/build-push-action@v5
      with:
        context: .
        push: true
        tags: ${{ steps.meta.outputs.tags }}
        labels: ${{ steps.meta.outputs.labels }}
```

## Repository Visibility

### Making Repositories Private
1. Go to repository Settings
2. Scroll to "Danger Zone"
3. Click "Change repository visibility"
4. Select "Private"

**Note**: Infrastructure deployment expects private repositories and is configured with GHCR authentication.

## Deployment Trigger

### Infrastructure Auto-Deploy
- Infrastructure pulls `:latest` tag automatically
- ECS services restart when new images are available
- Scheduled tasks use latest image on each execution

### Manual Infrastructure Update
If you need to deploy a specific version:
1. Update image tags in `config/prod.tfvars`
2. Run `terraform apply` to update ECS task definitions

## Troubleshooting

### Authentication Issues
```bash
# Verify GHCR login
docker pull ghcr.io/{github-username}/{product}-webapp:latest

# Check GitHub package permissions
# Go to github.com/settings/tokens and verify PAT scopes
```

### Image Pull Issues
- Ensure repository is private and GHCR credentials are configured in infrastructure
- Check image exists: `docker manifest inspect ghcr.io/{github-username}/{product}-webapp:latest`
- Verify image architecture matches ECS (linux/amd64)

### Build Issues
- Ensure Dockerfile is in repository root or adjust build context
- Check for any missing dependencies or build tools
- Test local build before pushing: `docker build -t test-image .`

## Security Considerations

1. **PAT Security**: Store GitHub PATs securely, rotate regularly
2. **Private Repositories**: Keep repositories private for proprietary code
3. **Image Scanning**: Consider adding container vulnerability scanning
4. **Secrets Management**: Never include secrets in container images

## Integration with Infrastructure

The infrastructure team maintains:
- GHCR authentication configuration in AWS Secrets Manager
- ECS task definitions that reference your images
- Monitoring and logging for deployed containers
- Scaling and resource allocation policies

Your images should:
- Expose appropriate ports (3000 for webapp)
- Handle environment variables for configuration
- Include proper health check endpoints
- Log to stdout/stderr for CloudWatch integration