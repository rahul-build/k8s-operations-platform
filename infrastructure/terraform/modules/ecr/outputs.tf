output "repository_urls" {
  description = "ECR repository URLs keyed by application component"
  value = {
    for name, repository in aws_ecr_repository.application :
    name => repository.repository_url
  }
}

output "repository_arns" {
  description = "ECR repository ARNs keyed by application component"
  value = {
    for name, repository in aws_ecr_repository.application :
    name => repository.arn
  }
}

output "repository_names" {
  description = "ECR repository names keyed by application component"
  value = {
    for name, repository in aws_ecr_repository.application :
    name => repository.name
  }
}
