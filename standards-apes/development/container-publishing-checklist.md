# Container Publishing Checklist

## Quick Start for Teams

### 🌐 **Webapp Team Checklist**

#### Prerequisites
- [ ] GitHub Personal Access Token with `write:packages` permission
- [ ] Docker installed and running
- [ ] Access to `{product}-webapp` repository

#### Steps
```bash
# 1. Login to GitHub Container Registry
echo $GITHUB_PAT | docker login ghcr.io -u {github-username} --password-stdin

# 2. Navigate to webapp repository
cd {product}-webapp

# 3. Build the image
docker build -t ghcr.io/{github-username}/{product}-webapp:latest .

# 4. Tag with commit SHA for versioning
docker tag ghcr.io/{github-username}/{product}-webapp:latest ghcr.io/{github-username}/{product}-webapp:$(git rev-parse --short HEAD)

# 5. Push both tags
docker push ghcr.io/{github-username}/{product}-webapp:latest
docker push ghcr.io/{github-username}/{product}-webapp:$(git rev-parse --short HEAD)
```

#### Requirements
- [ ] **Dockerfile** in repository root
- [ ] **Port 3000** exposed for web service
- [ ] **Health check endpoint** at `/health`
- [ ] **Environment variables** handled properly
- [ ] **Logs to stdout/stderr** for CloudWatch

---

### 📊 **Data Team Checklist**

#### Prerequisites
- [ ] GitHub Personal Access Token with `write:packages` permission
- [ ] Docker installed and running
- [ ] Access to `{product}-data` repository

#### Retrieval Service
```bash
# 1. Login to GHCR
echo $GITHUB_PAT | docker login ghcr.io -u {github-username} --password-stdin

# 2. Navigate to data repository
cd {product}-data

# 3. Build retrieval image
docker build -f Dockerfile.retrieval -t ghcr.io/{github-username}/{product}-data/retrieval:latest .

# 4. Tag with commit SHA
docker tag ghcr.io/{github-username}/{product}-data/retrieval:latest ghcr.io/{github-username}/{product}-data/retrieval:$(git rev-parse --short HEAD)

# 5. Push both tags
docker push ghcr.io/{github-username}/{product}-data/retrieval:latest
docker push ghcr.io/{github-username}/{product}-data/retrieval:$(git rev-parse --short HEAD)
```

#### Computation Service
```bash
# 1. Build computation image
docker build -f Dockerfile.computation -t ghcr.io/{github-username}/{product}-data/computation:latest .

# 2. Tag with commit SHA
docker tag ghcr.io/{github-username}/{product}-data/computation:latest ghcr.io/{github-username}/{product}-data/computation:$(git rev-parse --short HEAD)

# 3. Push both tags
docker push ghcr.io/{github-username}/{product}-data/computation:latest
docker push ghcr.io/{github-username}/{product}-data/computation:$(git rev-parse --short HEAD)
```

#### Requirements
- [ ] **Dockerfile.retrieval** for retrieval service
- [ ] **Dockerfile.computation** for computation service
- [ ] **Environment variables** handled (EIA_API_KEY, DATABASE_URL)
- [ ] **Exit codes** properly handled for scheduled tasks
- [ ] **Logs to stdout/stderr** for CloudWatch

---

## 🔐 **Authentication Setup**

### GitHub Personal Access Token
1. Go to **GitHub Settings** → **Developer settings** → **Personal access tokens** → **Tokens (classic)**
2. Generate new token with these scopes:
   - `write:packages` (allows pushing to GHCR)
   - `read:packages` (allows pulling from GHCR)
3. Save token securely: `export GITHUB_PAT=your_token_here`

### Test Authentication
```bash
# Verify login worked
docker pull ghcr.io/{github-username}/{product}-webapp:latest 2>/dev/null && echo "✅ Authentication working" || echo "❌ Authentication failed"
```

---

## 🚀 **Infrastructure Auto-Deploy**

Once images are pushed:
- Infrastructure pulls `:latest` tag automatically
- ECS services restart when new images are available
- Scheduled tasks use latest image on each execution

### Manual Deployment Trigger
```bash
# Force new deployment with latest images
aws ecs update-service \
  --cluster {product}-prod \
  --service web \
  --force-new-deployment
```

---

## ✅ **Verification**

### Check Images Exist
```bash
# Webapp
docker manifest inspect ghcr.io/{github-username}/{product}-webapp:latest

# Data services
docker manifest inspect ghcr.io/{github-username}/{product}-data/retrieval:latest
docker manifest inspect ghcr.io/{github-username}/{product}-data/computation:latest
```

### Repository Settings
- [ ] Repository visibility set to **Private**
- [ ] Container registry packages visible in GitHub
- [ ] All team members have appropriate access

---

## 📞 **Support**

**Questions?** Contact infrastructure team or refer to:
- [Full Container Deployment Guide](./container-deployment.md)
- [Architecture Documentation](../../product/architecture/2025-10-02-infra-arch-containers.md)
- [GitHub Container Registry Setup](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry)