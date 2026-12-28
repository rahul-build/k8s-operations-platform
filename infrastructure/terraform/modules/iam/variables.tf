variable "project_name" {
  description = "Project identifier"
  type        = string
}

variable "environment" {
  description = "Deployment environment"
  type        = string
}

variable "ecr_repository_arns" {
  description = "ECR repository ARNs GitHub Actions is allowed to publish images to"
  type        = list(string)
  nullable    = false
}
