variable "aws_region" {
  description = "AWS region."
  type        = string
  default     = "eu-central-1"
}
variable "environment" {
  description = "Environment label."
  type        = string
  default     = "dev"
}
variable "bucket_name" {
  description = "Globally unique S3 bucket name; set in terraform.tfvars."
  type        = string
  validation {
    condition     = can(regex("^[a-z0-9][a-z0-9-]{1,61}[a-z0-9]$", var.bucket_name))
    error_message = "Use 3-63 lowercase letters, digits or hyphens; start/end with letter or digit."
  }
}
