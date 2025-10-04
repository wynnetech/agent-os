# Configuration and Secrets Management Standards

## Overview
This document defines the standards and procedures for managing environment configuration and secrets across the {Product} project infrastructure.

## SOPS Age Key Management

### Primary Storage: Local Development Environment
The SOPS age encryption key is stored locally for daily operations:

```bash
# Standard location
~/.config/sops/age/keys.txt
```

### Backup Strategy: AWS Secrets Manager
For disaster recovery and team continuity, maintain an encrypted backup in AWS Secrets Manager.

#### Creating the Backup
```bash
# Create backup secret in AWS
aws secretsmanager create-secret \
  --name "{product}-prod/sops-age-key" \
  --description "Backup of SOPS age encryption key for disaster recovery" \
  --secret-string "$(cat ~/.config/sops/age/keys.txt)"
```

#### Retrieving the Backup
```bash
# Restore from AWS backup (emergency use only)
aws secretsmanager get-secret-value \
  --secret-id "{product}-prod/sops-age-key" \
  --query SecretString --output text > ~/.config/sops/age/keys.txt

# Set proper permissions
chmod 600 ~/.config/sops/age/keys.txt
```

### Key Rotation Process
1. Generate new age key pair
2. Re-encrypt all SOPS files with new key
3. Update backup in AWS Secrets Manager
4. Coordinate with team members for local key updates

### Access Control
- **Local Keys**: Individual developer responsibility
- **AWS Backup**: Restricted to senior DevOps/Admin roles
- **SOPS Files**: Version controlled, encrypted with age key

## Configuration File Structure

### Consistent File Naming Per Environment
**Critical**: Use consistent naming whether files are encrypted or not:

```bash
# File pattern: config/$ENV.tfvars and config/$ENV.backend.hcl
config/prod.tfvars         # Production configuration (encrypted)
config/prod.backend.hcl    # Production backend config (encrypted)
config/staging.tfvars      # Staging configuration (when needed)
config/staging.backend.hcl # Staging backend config (when needed)
```

**No .enc extensions**: Files use standard names but are encrypted in place with SOPS.
**No cleartext**: All files are encrypted before commit - no temporary unencrypted files.

### File Contents Structure
Each `config/$ENV.tfvars` file contains:

```hcl
# Environment configuration
environment    = "prod"
project_name   = "{product}"
aws_region     = "us-east-1"
vpc_cidr       = "10.0.0.0/16"

# Database connection
supabase_database_url = "postgresql://..."

# API credentials
eia_api_key = "..."

# Application secrets
session_secret = "..."

# GitHub Container Registry
ghcr_username = "github-username"
ghcr_token = "personal-access-token-with-read-packages"

# CloudFlare tunnel
cloudflare_tunnel_token = "..."

# Container image versions
web_image_tag = "latest"
retrieval_image_tag = "latest"
computation_image_tag = "latest"

# Monitoring
alert_email = "admin@example.com"
```

## Container Registry Secrets

### GitHub Container Registry (GHCR)
Private container images require authentication credentials stored in the single environment file:

### Personal Access Token Requirements
- **Scope**: `read:packages` for pulling private images
- **Expiration**: Set appropriate expiration (recommend 1 year maximum)
- **Storage**: Encrypted in single environment file, deployed to AWS Secrets Manager

## Terraform Usage

### Deploying with Encrypted Files
Use encrypted files with consistent naming:

```bash
# Production deployment
terraform init -backend-config=<(sops -d ../config/prod.backend.hcl)
terraform plan -var-file=<(sops -d ../config/prod.tfvars)
terraform apply -var-file=<(sops -d ../config/prod.tfvars)

# Staging deployment (when needed)
terraform init -backend-config=<(sops -d ../config/staging.backend.hcl)
terraform plan -var-file=<(sops -d ../config/staging.tfvars)
terraform apply -var-file=<(sops -d ../config/staging.tfvars)
```

### File Management
- **Editing**: `sops config/prod.tfvars` or `sops config/prod.backend.hcl`
- **Viewing**: `sops -d config/prod.tfvars` or `sops -d config/prod.backend.hcl`
- **Encrypting**: `sops -e -i config/prod.tfvars` (in-place encryption)
- **Pattern**: Always use standard names, encrypted in place

## Security Principles

1. **Defense in Depth**: Multiple layers of encryption and access control
2. **Principle of Least Privilege**: Grant minimum required permissions
3. **Regular Rotation**: Establish rotation schedules for all secrets
4. **Audit Trail**: All secret access should be logged and auditable
5. **Backup and Recovery**: Maintain secure backups for business continuity

## Emergency Procedures

### Lost SOPS Key
1. Retrieve backup from AWS Secrets Manager
2. Verify key integrity
3. Update local configuration
4. Test decryption of critical secrets

### Compromised Secrets
1. Immediately rotate affected secrets
2. Update all systems using the compromised secrets
3. Review access logs for unauthorized usage
4. Update documentation and notify team

## Related Documentation
- [SOPS Configuration](../tech/tech-sops.md)
- [AWS Secrets Manager Integration](../../infra/aws-secrets-manager.md)
- [Development Standards](../development/standards-01-spec.md)