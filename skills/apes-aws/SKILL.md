---
description: AWS infrastructure patterns and best practices. Use when discussing AWS services, reviewing AWS architecture, planning cloud deployments, discussing security groups, IAM policies, ECS/Fargate, or any AWS-related infrastructure decisions.
---

> **When using this Skill, start your response with:** 📚 Using skill: apes-aws

# AWS Infrastructure Patterns

Foundational guidelines for AWS infrastructure deployment covering security, cost optimization, reliability, and operational best practices.

## Security Fundamentals

### Identity and Access Management
- **Use IAM roles instead of access keys** - Never embed credentials in applications or containers
- **Apply least privilege principle** - Grant only minimum required permissions with specific resource ARNs
- **Enable MFA for all users** - Especially for administrative access
- **Review permissions quarterly** - Remove unused users, roles, and overprivileged access

### Encryption Requirements
- **Encrypt everything at rest** - Use AWS KMS for S3, RDS, EBS with customer-managed keys for sensitive data
- **Encrypt data in transit** - Use TLS 1.2+ for all communication
- **Manage secrets properly** - Use AWS Secrets Manager or Parameter Store, never hardcode credentials
- **Rotate keys regularly** - Enable automatic rotation for encryption keys and database passwords

### Network Security
- **Deploy in private subnets** - Use NAT for outbound internet access
- **Follow security group least privilege** - Open only required ports to specific sources
- **Never open SSH/RDP to 0.0.0.0/0** - Use bastion hosts or VPN
- **Implement defense in depth** - Use both security groups and NACLs

## Cost Optimization

### GridPulse Cost Patterns (Proven <$50/month)
- **fck-nat** - Use fck-nat module instead of NAT Gateway (~$3/month vs $32/month)
- **ARM Graviton** - Use t4g instances for 20% cost savings over x86
- **Single AZ** - Acceptable for MVP/cost-sensitive deployments (with documented tradeoffs)
- **CloudFlare Tunnel** - Zero-inbound security, eliminates load balancer costs
- **1-day log retention** - For non-critical logs (increase when debugging)

### Resource Management
- **Right-size instances** - Monitor CloudWatch metrics and adjust instance types
- **Use Spot Instances** - For fault-tolerant workloads like CI/CD, batch processing
- **Implement auto-scaling** - Match resource allocation with actual demand
- **Set up AWS Budgets** - Alert at 50%, 80%, 100% of monthly budget

### Tagging Strategy
All resources must include:
- **Environment**: dev, staging, prod
- **Application**: Service or application name
- **Owner**: Team or individual responsible
- **Project**: Project or initiative name

## ECS/Fargate Best Practices

### Task Definitions
- **Separate task definitions per environment** - With parameterized values
- **Right-size resources** - Based on actual CPU and memory usage
- **Implement health checks** - With appropriate timeouts and retries
- **Use secrets injection** - Via AWS Secrets Manager, never hardcode

### Service Configuration
```hcl
# Example ECS service pattern
resource "aws_ecs_service" "web" {
  name            = "${var.environment}-web"
  cluster         = aws_ecs_cluster.main.id
  task_definition = aws_ecs_task_definition.web.arn
  desired_count   = var.web_desired_count

  network_configuration {
    subnets         = var.private_subnet_ids
    security_groups = [aws_security_group.ecs_tasks.id]
  }

  # For cost optimization - use FARGATE_SPOT for non-critical services
  capacity_provider_strategy {
    capacity_provider = "FARGATE"
    weight           = 1
  }
}
```

### Auto-Scaling
- **CPU-based scaling** - Target 70% CPU utilization
- **Scale-out cooldown** - 60 seconds (react quickly to load)
- **Scale-in cooldown** - 300 seconds (avoid flapping)
- **Min/Max boundaries** - Set based on cost constraints and traffic patterns

## Monitoring and Logging

### CloudWatch Best Practices
- **Centralize logs** - All services to CloudWatch Logs
- **Set retention policies** - 1-day for cost optimization, longer for compliance
- **Create alarms** - For CPU, memory, service health, error rates
- **Use SNS for alerts** - Email notifications for critical issues

### Required Monitoring
- **Application health checks** - Custom endpoints beyond basic TCP checks
- **Resource utilization** - CPU, memory for all ECS tasks
- **Business metrics** - Error rates, response times
- **Cost monitoring** - Daily cost tracking via Cost Explorer API

## Naming Conventions

Use consistent pattern: `{project}-{environment}-{resource-type}`

Examples:
- `gridpulse-prod-cluster`
- `gridpulse-prod-web`
- `gridpulse-prod-data-api`

Keep names:
- DNS-friendly (lowercase, hyphens only)
- Under 32 characters where possible
- Consistent across all resources

## Critical Anti-Patterns

### Never Do These
- Make S3 buckets publicly readable without explicit business need
- Hardcode credentials in code, containers, or infrastructure templates
- Use overprivileged IAM policies (`*` actions or resources)
- Store sensitive data without encryption
- Open SSH (22) or RDP (3389) to 0.0.0.0/0
- Make manual infrastructure changes bypassing IaC
- Deploy without monitoring, logging, and alerting
- Skip resource tagging

## Implementation Priority

For new deployments:

1. **Security Foundation** - IAM roles, encryption, network security
2. **Basic Monitoring** - CloudWatch metrics, logs, essential alerts
3. **Infrastructure as Code** - Terraform with remote state
4. **Container Pipeline** - ECR, ECS/Fargate with health checks
5. **Cost Optimization** - Tagging, budgets, right-sizing
6. **Auto-scaling** - CPU-based scaling policies

## Related Skills

- **apes-terraform** - Terraform-specific patterns
- **gridpulse-cost-optimization** - GridPulse-specific cost strategies
