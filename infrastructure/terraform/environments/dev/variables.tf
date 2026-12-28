variable "aws_region" {
  description = "AWS region where the development infrastructure will be deployed"
  type        = string
  nullable    = false
}

variable "project_name" {
  description = "Project identifier used for AWS resource naming"
  type        = string
  default     = "k8s-operations-platform"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "dev"
}

variable "cluster_endpoint_public_access_cidrs" {
  description = "Public IPv4 CIDRs allowed to access the EKS Kubernetes API"
  type        = list(string)
  nullable    = false

  validation {
    condition = (
      length(var.cluster_endpoint_public_access_cidrs) > 0 &&
      alltrue([
        for cidr in var.cluster_endpoint_public_access_cidrs :
        can(cidrnetmask(cidr))
      ])
    )
    error_message = "Provide at least one valid IPv4 CIDR for EKS API access."
  }
}

variable "eks_admin_principal_arn" {
  description = "IAM principal granted EKS cluster administrator access"
  type        = string
  nullable    = false
}
