resource "aws_vpc" "main" {
  cidr_block = var.vpc_cidr

  enable_dns_support   = true
  enable_dns_hostnames = true

  lifecycle {
    precondition {
      condition     = length(data.aws_availability_zones.available.names) >= var.availability_zone_count
      error_message = "The selected AWS region does not have enough available Availability Zones."
    }

    precondition {
      condition     = local.subnet_cidrs_are_valid
      error_message = "All subnet CIDRs must be valid IPv4 CIDR blocks."
    }

    precondition {
      condition     = local.subnet_cidrs_are_unique
      error_message = "Public and private subnet CIDR blocks must be unique."
    }
  }

  tags = {
    Name = "${var.project_name}-${var.environment}-vpc"
  }
}
