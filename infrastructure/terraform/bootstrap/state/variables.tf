variable "aws_region" {
  description = "AWS region where the Terraform state bucket will be created"
  type        = string
  nullable    = false
}

variable "project_name" {
  description = "Project identifier"
  type        = string
  default     = "k8s-operations-platform"
}
