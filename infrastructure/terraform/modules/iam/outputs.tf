output "eks_cluster_role_arn" {
  description = "IAM role ARN used by the EKS control plane"
  value       = aws_iam_role.eks_cluster.arn

  depends_on = [
    aws_iam_role_policy_attachment.eks_cluster
  ]
}

output "eks_cluster_role_name" {
  description = "IAM role name used by the EKS control plane"
  value       = aws_iam_role.eks_cluster.name
}

output "eks_node_role_arn" {
  description = "IAM role ARN used by EKS worker nodes"
  value       = aws_iam_role.eks_node.arn

  depends_on = [
    aws_iam_role_policy_attachment.eks_node_worker,
    aws_iam_role_policy_attachment.eks_node_ecr
  ]
}

output "eks_node_role_name" {
  description = "IAM role name used by EKS worker nodes"
  value       = aws_iam_role.eks_node.name
}

output "vpc_cni_role_arn" {
  description = "IAM role ARN for the VPC CNI Pod Identity association"
  value       = aws_iam_role.vpc_cni.arn

  depends_on = [
    aws_iam_role_policy_attachment.vpc_cni
  ]
}
output "github_actions_role_arn" {
  description = "IAM role ARN assumed by GitHub Actions through OIDC"
  value       = aws_iam_role.github_actions.arn
}