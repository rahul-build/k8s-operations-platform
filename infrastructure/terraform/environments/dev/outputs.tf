output "vpc_id" {
  description = "ID of the development VPC"
  value       = module.networking.vpc_id
}

output "public_subnet_ids" {
  description = "IDs of the public subnets"
  value       = module.networking.public_subnet_ids
}

output "private_subnet_ids" {
  description = "IDs of the private subnets"
  value       = module.networking.private_subnet_ids
}

output "availability_zones" {
  description = "Availability Zones selected for the network"
  value       = module.networking.availability_zones
}

output "eks_cluster_role_arn" {
  description = "IAM role ARN for the EKS control plane"
  value       = module.iam.eks_cluster_role_arn
}

output "eks_node_role_arn" {
  description = "IAM role ARN for EKS worker nodes"
  value       = module.iam.eks_node_role_arn
}

output "ecr_repository_urls" {
  description = "ECR repository URLs for application images"
  value       = module.ecr.repository_urls
}

output "ecr_repository_arns" {
  description = "ECR repository ARNs for application images"
  value       = module.ecr.repository_arns
}

output "eks_cluster_name" {
  description = "EKS cluster name"
  value       = module.eks.cluster_name
}

output "eks_cluster_endpoint" {
  description = "EKS Kubernetes API endpoint"
  value       = module.eks.cluster_endpoint
}

output "eks_cluster_arn" {
  description = "EKS cluster ARN"
  value       = module.eks.cluster_arn
}

output "eks_node_group_arn" {
  description = "EKS managed node group ARN"
  value       = module.eks.node_group_arn
}
output "github_actions_role_arn" {
  description = "IAM role ARN used by GitHub Actions to publish images to ECR"
  value       = module.iam.github_actions_role_arn
}