terraform {
  required_version = ">= 1.14.2, < 1.18.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}
