locals {
  availability_zones = slice(
    data.aws_availability_zones.available.names,
    0,
    var.availability_zone_count
  )

  all_subnet_cidrs = concat(
    var.public_subnet_cidrs,
    var.private_subnet_cidrs
  )

  subnet_cidrs_are_valid = alltrue([
    for cidr in local.all_subnet_cidrs :
    can(cidrnetmask(cidr))
  ])

  subnet_cidrs_are_unique = (
    length(distinct(local.all_subnet_cidrs)) ==
    length(local.all_subnet_cidrs)
  )
}
