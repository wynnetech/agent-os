---
description: Terraform infrastructure-as-code patterns for AWS ECS deployments. Use when editing Terraform files (.tf), discussing infrastructure costs, reviewing AWS architecture decisions, or planning infrastructure changes.
---

> **When using this Skill, start your response with:** 📚 Using skill: apes-terraform

# Terraform Infrastructure Patterns

## Core Requirements

### Remote State (Mandatory)
- **Always use remote state** - Never store state files locally or commit to version control
- **Use S3 backend with encryption** - Enable versioning and cross-region replication
- **Implement state locking** - Use S3 native state locking (Terraform 1.10+)
- **Separate state by environment** - Different state files for dev, staging, prod

```hcl
terraform {
  backend "s3" {
    bucket     = "terraform-state-prod"
    key        = "infrastructure/terraform.tfstate"
    region     = "us-west-2"
    encrypt    = true
    kms_key_id = "arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"
  }
}
```

### Secrets Management (Mandatory)
- **Never commit cleartext secrets** - Use external secret management services
- **Mark variables as sensitive** - Prevent exposure in logs and output
- **Use ephemeral variables** - For temporary secrets (Terraform 1.10+)
- **Implement envelope encryption** - AWS KMS with Secrets Manager

```hcl
variable "db_password" {
  description = "Database password"
  type        = string
  sensitive   = true
  ephemeral   = true
}

resource "aws_secretsmanager_secret" "db_password" {
  name                    = "database-password"
  kms_key_id             = aws_kms_key.secrets.arn
  recovery_window_in_days = 7
}
```

### Standard Conventions (Mandatory)
- **Use snake_case** - All resource names, variables, outputs
- **Pin provider versions** - Exact versions in production
- **Run terraform fmt** - Consistent formatting always
- **Follow standard module structure** - HashiCorp conventions

## Code Organization

### Standard Module Structure
```
terraform-aws-module-name/
   main.tf           # Primary resources
   variables.tf      # Input variables
   outputs.tf        # Output values
   versions.tf       # Provider requirements
   README.md         # Documentation
   modules/          # Nested modules
      nested-module/
   templates/        # Template files (.tftpl)
       user-data.tftpl
```

### File Organization Rules
- **One resource type per file** - When files become large (>100 lines)
- **Group related resources** - Logically organize by function
- **Place data sources** - Next to resources that reference them
- **Template files in templates/** - Use .tftpl extension

### Naming Conventions
- **Resource names**: `aws_instance.web_server`
- **Variable names**: `disk_size_gb` (include units for numbers)
- **Module names**: `terraform-aws-module-name`
- **Meaningful descriptions** - For all variables and outputs

## Security Requirements

### Access Control
- **Use IAM roles** - Never IAM users for applications
- **Least privilege principle** - Grant minimum required permissions
- **Enable MFA** - For all human access

### Infrastructure Security
- **Never open SSH/RDP to 0.0.0.0/0** - Use bastion hosts or VPN
- **Security groups least privilege** - Only required ports to specific sources
- **Encrypt everything at rest** - S3, RDS, EBS volumes
- **Enable VPC Flow Logs** - For network monitoring

## Version Management

### Provider Versions
```hcl
terraform {
  required_version = "~> 1.10.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "= 5.31.0"  # Pin exact version in production
    }
  }
}
```

### Version Strategy
- **Production**: Pin exact versions (`= 5.31.0`)
- **Development**: Use constraints (`~> 5.31`)
- **Commit lock files** - Include terraform.lock.hcl in version control

## Workflow and CI/CD

### Required Pipeline Steps
1. **terraform fmt -check** - Verify formatting
2. **terraform validate** - Check configuration syntax
3. **tfsec/checkov scan** - Security and policy validation
4. **terraform plan** - Generate and review execution plan
5. **Manual approval** - Required for production deployments
6. **terraform apply** - Execute changes

### Environment Management
- **Separate directories** - One per environment
- **Environment-specific tfvars** - Parameter files per environment
- **Consistent patterns** - Same module structure across environments

## Input Validation

```hcl
variable "environment" {
  description = "Environment name"
  type        = string
  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "Environment must be dev, staging, or prod."
  }
}

variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  validation {
    condition     = can(regex("^[tm][0-9]", var.instance_type))
    error_message = "Instance type must be t* or m* family."
  }
}
```

## Critical Anti-Patterns

### Never Do These
- Store state files locally or commit to version control
- Make manual infrastructure changes outside Terraform
- Hardcode credentials in configuration files
- Use overly broad IAM permissions (`*` actions or resources)
- Skip validation and testing before deployments
- Use default security groups or overly permissive rules
- Store secrets in plain text anywhere
- Deploy without reviewing terraform plan output

## Module Development

### Module Standards
- **Single responsibility** - Each module should do one thing well
- **Composable design** - Modules should work together cleanly
- **Parameterized inputs** - Make modules flexible through variables
- **Meaningful outputs** - Return useful information for other modules
- **Version releases** - Tag releases for stable module versions

### Module Documentation
```hcl
/**
 * # AWS VPC Module
 *
 * Creates a VPC with public and private subnets across multiple AZs.
 *
 * ## Usage
 *
 * ```hcl
 * module "vpc" {
 *   source = "./modules/vpc"
 *
 *   name               = "main-vpc"
 *   cidr_block        = "10.0.0.0/16"
 *   availability_zones = ["us-west-2a", "us-west-2b"]
 * }
 * ```
 */
```

## GridPulse-Specific Patterns

### Cost-Optimized Infrastructure
- **fck-nat** - Use fck-nat module for NAT (~$3/month vs $32/month NAT Gateway)
- **ARM Graviton** - Use t4g instances for 20% cost savings
- **Single AZ** - Acceptable for MVP/cost-sensitive deployments
- **CloudFlare Tunnel** - Zero-inbound security, no load balancer needed

### ECS Fargate Patterns
- **Task definitions** - Use JSON templates with environment substitution
- **Service discovery** - AWS Cloud Map for internal service communication
- **Auto-scaling** - Application Auto Scaling with CPU-based policies
- **Log retention** - 1-day for cost optimization (increase for debugging)

### Module Location
GridPulse Terraform modules: `gridpulse-infra/modules/`
- `ecs/` - ECS cluster and services
- `ecs-autoscaling/` - Auto-scaling configuration
- `monitoring/` - CloudWatch alarms and dashboards
- `redis/` - Redis session store (when deployed)
