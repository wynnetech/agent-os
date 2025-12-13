# Spec: Terraform Module Standards Compliance

## Metadata

**Spec Purpose**: Bring ECS autoscaling module into compliance with APES Terraform standards for reuse in APES framework
**Status**: 📋 Research
**Priority**: Medium
**Created**: 2025-12-10
**Updated**: 2025-12-10
**Owner**: @devops
**Epic**: [Epic 5: APES Framework Generalization](../../epics/2025-10-02-epic-apes-generalization/epic.md)

## User Story

As a consultant using APES framework templates, I want Terraform modules that follow documented standards so that I can reuse them across client projects with confidence in their quality and maintainability.

## Background

During a review of the ECS autoscaling module (`gridpulse-infra/terraform/modules/ecs-autoscaling/`), several gaps were identified against the APES Terraform standards defined in `.claude/skills/apes-terraform/`. This spec addresses those gaps to prepare the module for extraction into the APES framework.

### Current State

The module provides functional ECS auto-scaling with:
- AWS Application Auto Scaling target configuration
- CPU-based target tracking scaling policy
- CloudWatch alarm for scale-out monitoring

### Issues Identified

| Issue | Severity | Impact |
|-------|----------|--------|
| Missing `versions.tf` | High | No provider version pinning, potential drift |
| No input validation | Medium | Invalid values accepted silently |
| Type inconsistencies in alarm | Low | Strings used where numbers expected |
| SNS topic required (not optional) | Medium | Module unusable without alerting |
| Missing module documentation | Low | Poor developer experience |
| CloudWatch metric may be invalid | Medium | `DesiredTaskCount` not a standard ECS metric |

## Technical Approach

### Overview

Apply APES Terraform standards to the ecs-autoscaling module through targeted fixes that maintain backward compatibility while improving quality, validation, and documentation.

### Technical Design

#### 1. Add `versions.tf`

Create provider version constraints following APES standards:

```hcl
# versions.tf
terraform {
  required_version = "~> 1.10.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = ">= 5.0"
    }
  }
}
```

#### 2. Add Input Validation

Add validation blocks to `variables.tf`:

```hcl
variable "min_capacity" {
  description = "Minimum number of tasks"
  type        = number
  default     = 1
  validation {
    condition     = var.min_capacity >= 0
    error_message = "min_capacity must be non-negative."
  }
}

variable "max_capacity" {
  description = "Maximum number of tasks"
  type        = number
  default     = 3
  validation {
    condition     = var.max_capacity >= 1
    error_message = "max_capacity must be at least 1."
  }
}

variable "target_cpu_utilization" {
  description = "Target CPU utilization percentage (1-100)"
  type        = number
  default     = 70
  validation {
    condition     = var.target_cpu_utilization >= 1 && var.target_cpu_utilization <= 100
    error_message = "target_cpu_utilization must be between 1 and 100."
  }
}

variable "scale_in_cooldown" {
  description = "Scale-in cooldown period in seconds"
  type        = number
  default     = 300
  validation {
    condition     = var.scale_in_cooldown >= 0
    error_message = "scale_in_cooldown must be non-negative."
  }
}

variable "scale_out_cooldown" {
  description = "Scale-out cooldown period in seconds"
  type        = number
  default     = 60
  validation {
    condition     = var.scale_out_cooldown >= 0
    error_message = "scale_out_cooldown must be non-negative."
  }
}
```

#### 3. Fix Type Inconsistencies

In `main.tf`, change string values to numbers in CloudWatch alarm:

```hcl
# Before (incorrect - using strings)
evaluation_periods  = "1"
period              = "60"

# After (correct - using numbers)
evaluation_periods  = 1
period              = 60
```

#### 4. Make SNS Topic Optional

Update `variables.tf`:

```hcl
variable "sns_topic_arn" {
  description = "SNS topic ARN for scaling alerts (optional, alarm created only if provided)"
  type        = string
  default     = null
}
```

Update `main.tf` to conditionally create the alarm:

```hcl
resource "aws_cloudwatch_metric_alarm" "scale_out_alarm" {
  count = var.sns_topic_arn != null ? 1 : 0

  # ... existing configuration ...
  alarm_actions = [var.sns_topic_arn]
}
```

Update `outputs.tf` to handle conditional resource:

```hcl
output "scale_out_alarm_arn" {
  description = "CloudWatch alarm ARN for scale-out events (null if SNS topic not provided)"
  value       = var.sns_topic_arn != null ? aws_cloudwatch_metric_alarm.scale_out_alarm[0].arn : null
}
```

#### 5. Add Module Documentation Header

Add to top of `main.tf`:

```hcl
/**
 * # ECS Auto-Scaling Module
 *
 * Implements CPU-based target tracking auto-scaling for ECS Fargate services.
 * Part of the APES Framework cost-optimized infrastructure patterns.
 *
 * ## Features
 *
 * - Target tracking scaling based on CPU utilization
 * - Configurable min/max capacity and cooldown periods
 * - Optional CloudWatch alarm for scale-out notifications
 *
 * ## Usage
 *
 * ```hcl
 * module "api_autoscaling" {
 *   source = "./modules/ecs-autoscaling"
 *
 *   cluster_name           = "my-cluster"
 *   service_name           = "api-service"
 *   min_capacity           = 1
 *   max_capacity           = 5
 *   target_cpu_utilization = 70
 *
 *   # Optional: Enable scaling alerts
 *   sns_topic_arn = aws_sns_topic.alerts.arn
 * }
 * ```
 *
 * ## Cost Optimization
 *
 * This module supports APES cost optimization by:
 * - Scaling to zero-ish (min_capacity=1) during low traffic
 * - Rapid scale-out (60s cooldown) for traffic spikes
 * - Slower scale-in (300s cooldown) to prevent flapping
 */
```

#### 6. Fix CloudWatch Metric

Replace `DesiredTaskCount` (not a standard ECS metric) with a proper ECS metric:

**Option A: Remove the alarm** (Recommended)
The auto-scaling policies already have built-in CloudWatch alarms. A separate monitoring alarm may be redundant.

**Option B: Use CPUUtilization metric**
```hcl
resource "aws_cloudwatch_metric_alarm" "high_cpu_alarm" {
  count = var.sns_topic_arn != null ? 1 : 0

  alarm_name          = "${var.service_name}-high-cpu"
  comparison_operator = "GreaterThanThreshold"
  evaluation_periods  = 2
  metric_name         = "CPUUtilization"
  namespace           = "AWS/ECS"
  period              = 60
  statistic           = "Average"
  threshold           = var.target_cpu_utilization
  alarm_description   = "Alert when ${var.service_name} CPU exceeds scaling target"
  alarm_actions       = [var.sns_topic_arn]

  dimensions = {
    ServiceName = var.service_name
    ClusterName = var.cluster_name
  }
}
```

### Data Models

No database changes required.

### API Contracts

No API changes required.

## Acceptance Criteria

- WHEN I run `terraform validate` THEN the module SHALL pass without errors
- WHEN I provide invalid variable values THEN Terraform SHALL reject with clear error messages
- WHEN I omit `sns_topic_arn` THEN the module SHALL deploy without the CloudWatch alarm
- WHEN I review `versions.tf` THEN I SHALL see pinned provider versions
- WHEN I read `main.tf` THEN I SHALL see module documentation explaining usage

## Technical Requirements

- [ ] Create `versions.tf` with Terraform and AWS provider version constraints
- [ ] Add validation blocks to all numeric variables in `variables.tf`
- [ ] Fix type inconsistencies (strings → numbers) in `main.tf`
- [ ] Make `sns_topic_arn` optional with conditional alarm creation
- [ ] Add module documentation header to `main.tf`
- [ ] Fix or remove invalid CloudWatch metric alarm
- [ ] Update variable descriptions to include units where applicable
- [ ] Run `terraform fmt` to ensure consistent formatting
- [ ] Validate module with `terraform validate`
- [ ] Test deployment with `make plan ENV=prod`

## Architecture & Design Decisions

### Related ADRs

- ADR: APES Skills-First Evolution (references Terraform standards in skills)

### Alternatives Considered

**Keep alarm with DesiredTaskCount:**
Rejected - This metric doesn't exist in standard ECS CloudWatch metrics. The alarm would never trigger.

**Make all variables optional with complex defaults:**
Rejected - Over-engineering. Only `sns_topic_arn` needs to be optional.

### Out of Scope

- Adding memory-based scaling policy (future enhancement)
- Multi-metric scaling (step scaling policies)
- Scheduled scaling actions
- Predictive scaling

## Success Metrics

- **Primary Metric**: Module passes all APES Terraform standards checks
- **Secondary Metrics**:
  - Zero Terraform validation errors
  - All variables have validation rules
  - Module works with and without SNS topic

## Definition of Done

- [ ] All acceptance criteria met
- [ ] All technical requirements completed
- [ ] `terraform validate` passes
- [ ] `terraform fmt -check` passes
- [ ] Module tested with `make plan ENV=prod`
- [ ] No changes to existing infrastructure (backward compatible)
- [ ] Code reviewed and approved
- [ ] Documentation updated in module header

## Workplan

### Implementation Tasks

- [ ] **Task 1**: Add versions.tf and validation
  - **Dependencies**: None
  - **Scope**: Create versions.tf, add validation blocks to variables.tf
  - **Key Deliverables**:
    - New `versions.tf` file with provider constraints
    - Validation blocks for min_capacity, max_capacity, target_cpu_utilization, cooldowns
    - Updated variable descriptions with units
  - **Acceptance Criteria**: `terraform validate` passes, invalid values rejected

- [ ] **Task 2**: Fix types and make SNS optional
  - **Dependencies**: Task 1
  - **Scope**: Fix string→number types, make alarm conditional
  - **Key Deliverables**:
    - Fixed `evaluation_periods` and `period` types in main.tf
    - Conditional CloudWatch alarm resource
    - Updated outputs.tf for conditional resource
  - **Acceptance Criteria**: Module deploys with and without sns_topic_arn

- [ ] **Task 3**: Documentation and validation
  - **Dependencies**: Task 2
  - **Scope**: Add module header, fix/remove invalid metric, final validation
  - **Key Deliverables**:
    - Module documentation header in main.tf
    - Fixed or removed DesiredTaskCount alarm
    - Passing terraform fmt and validate
  - **Acceptance Criteria**: All standards checks pass, deployment successful

### Summary

- **Total Tasks**: 3 implementation tasks
- **Critical Path**: Task 1 → Task 2 → Task 3
- **Estimated Impact**: Backward compatible improvements, no infrastructure changes
