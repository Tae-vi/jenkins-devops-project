variable "aws_region" {
  type        = string
  description = "AWS region"
  default     = "eu-north-1"
}
variable "cluster_name" {
  type        = string
  default     = "retailmart-eks"
}
variable "vpc_cidr" {
  type        = string
  default     = "10.40.0.0/16"
}
variable "availability_zones" {
  type        = list(string)
  default     = ["eu-north-1a", "eu-north-1b"]
}
variable "cluster_admin_cidr" {
  type        = string
  description = "Your trusted public IP in CIDR notation, e.g. 203.0.113.10/32"
}
