# AWS General Guidelines

These are foundational guidelines for all AWS infrastructure deployment. Specific service guidelines (VPC, ECS, etc.) will reference these core principles.

## Security Fundamentals

### Identity and Access Management
- **Use IAM roles instead of access keys** - Never embed credentials in applications or containers
- **Apply least privilege principle** - Grant only minimum required permissions with specific resource ARNs
- **Enable MFA for all users** - Especially for administrative access
- **Review permissions quarterly** - Remove unused users, roles, and overprivileged access

### Encryption Requirements
- **Encrypt everything at rest** - Use AWS KMS for S3, RDS, EBS with customer-managed keys for sensitive data
- **Encrypt data in transit** - Use TLS 1.2+ for all communication, configure strong SSL policies on load balancers
- **Manage secrets properly** - Use AWS Secrets Manager or Systems Manager Parameter Store, never hardcode credentials
- **Rotate keys regularly** - Enable automatic rotation for encryption keys and database passwords

### Network Security
- **Deploy in private subnets** - Use NAT gateways for outbound internet access
- **Follow security group least privilege** - Open only required ports to specific sources
- **Use WAF protection** - Deploy AWS WAF on application load balancers
- **Implement defense in depth** - Use both security groups and NACLs

## Cost Optimization

### Resource Management
- **Right-size instances** - Monitor CloudWatch metrics and adjust instance types accordingly
- **Use Reserved Instances** - Commit to 1-3 year terms for predictable workloads (20-40% savings)
- **Leverage Spot Instances** - For fault-tolerant workloads like CI/CD, batch processing
- **Implement auto-scaling** - Match resource allocation with actual demand

### Tagging Strategy
All resources must include these tags:
- **Environment**: dev, staging, prod
- **Application**: Service or application name
- **CostCenter**: Business unit responsible for costs
- **Owner**: Team or individual responsible
- **Project**: Project or initiative name

### Cost Monitoring
- **Set up AWS Budgets** - Alert at 50%, 80%, 100% of monthly budget
- **Enable cost anomaly detection** - Identify unusual spending patterns
- **Review monthly** - Conduct cost optimization reviews with teams
- **Implement lifecycle policies** - Automatically transition S3 data to cheaper storage

## Reliability and Availability

### Multi-AZ Deployment
- **Deploy across 3+ Availability Zones** - Ensure resilience against AZ failures
- **Use RDS Multi-AZ** - For production databases with automatic failover
- **Configure health checks** - On load balancers across all AZs
- **Design stateless applications** - Enable seamless failover between AZs

### Disaster Recovery
Choose appropriate strategy based on requirements:
- **Backup and Restore** (RTO: hours, RPO: hours): Automated backups with cross-region replication
- **Pilot Light** (RTO: minutes, RPO: minutes): Core services in standby mode
- **Warm Standby** (RTO: minutes, RPO: seconds): Scaled-down production version
- **Multi-Site Active** (RTO: seconds, RPO: near-zero): Full capacity in multiple regions

### Backup Requirements
- **Use AWS Backup service** - Centralized backup management
- **Store backups cross-region** - At least one additional region for critical data
- **Test restore procedures** - Quarterly testing for critical systems
- **Use S3 Object Lock** - Protect backups from ransomware

## Monitoring and Logging

### Observability
- **Implement three pillars** - Metrics, logging, and distributed tracing
- **Use dedicated monitoring account** - Aggregate telemetry from all environments
- **Link metrics, logs, and traces** - Using correlation IDs for comprehensive debugging

### CloudWatch Best Practices
- **Publish custom metrics** - Use Embedded Metric Format (EMF) for efficiency
- **Centralize logs** - All services to CloudWatch Logs with proper retention
- **Create role-based dashboards** - Different views for different stakeholders
- **Set up proactive alerts** - Based on business metrics, not just infrastructure

### Required Monitoring
- **Application health checks** - Custom endpoints beyond basic TCP checks
- **Resource utilization** - CPU, memory, disk, network for all resources
- **Business metrics** - Error rates, response times, user activity
- **Security events** - Failed logins, privilege escalation attempts

## Resource Organization

### Account Structure
- **Use multi-account strategy** - Separate accounts for dev, staging, production
- **Implement service control policies** - Guardrails to prevent risky actions
- **Share common services** - Monitoring, logging, CI/CD in dedicated accounts

### Naming Conventions
Use consistent pattern: `{environment}-{application}-{resource-type}-{identifier}`
- Keep names DNS-friendly (lowercase, hyphens only)
- Adapt for resource-specific requirements
- Maintain consistency across all resources

## Container Deployment

### ECR Requirements
- **Enable vulnerability scanning** - Block deployments with critical vulnerabilities
- **Use immutable tags** - Prevent accidental overwrites of production images
- **Implement lifecycle policies** - Automatically clean up old images
- **Replicate across regions** - For disaster recovery requirements

### ECS/Fargate Best Practices
- **Separate task definitions** - Per environment with parameterized values
- **Right-size resources** - Based on actual CPU and memory usage
- **Implement health checks** - With appropriate timeouts and retries
- **Use secrets injection** - Never hardcode credentials in containers

## Infrastructure as Code

### General Requirements
- **Store all code in Git** - With proper branching strategies
- **Use separate environments** - Different stacks/workspaces per environment
- **Implement remote state** - Encrypted storage for state files
- **Check for drift regularly** - Remediate through code, not manual changes

### Code Organization
- **Create reusable modules** - For common infrastructure patterns
- **Parameterize configurations** - Environment-specific values
- **Document everything** - README files with setup and architecture
- **Test infrastructure code** - Use testing frameworks like Terratest

## Critical Anti-Patterns to Avoid

### L Never Do These
- Make S3 buckets publicly readable without explicit business need
- Hardcode credentials in code, containers, or infrastructure templates
- Use overprivileged IAM policies or admin access for regular operations
- Store sensitive data without encryption
- Open SSH (22) or RDP (3389) to 0.0.0.0/0
- Make manual infrastructure changes bypassing IaC
- Deploy production workloads in single AZ
- Operate without monitoring, logging, and alerting
- Skip resource tagging
- Deploy without backup and recovery procedures

## Implementation Priority

For new deployments, implement in this order:

1. **Security Foundation** - IAM roles, encryption, network security
2. **Basic Monitoring** - CloudWatch metrics, logs, essential alerts
3. **Infrastructure as Code** - Version controlled, tested IaC
4. **Container Pipeline** - ECR, ECS/Fargate with health checks
5. **Cost Optimization** - Tagging, budgets, right-sizing
6. **Advanced Observability** - Tracing, comprehensive dashboards
7. **Disaster Recovery** - Backup strategy, cross-region capabilities

## Related Guidelines

- **[tech-01-terraform.md](tech-01-terraform.md)** - Terraform-specific implementation
- **tech-aws-vpc.md** - VPC design and security (coming soon)
- **tech-aws-ecs.md** - ECS/Fargate deployment patterns (coming soon)