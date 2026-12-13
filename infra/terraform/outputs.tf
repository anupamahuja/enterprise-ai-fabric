output "data_bucket_name" {
  description = "Private project data bucket name."
  value       = aws_s3_bucket.data_lake.id
}
output "data_bucket_arn" {
  description = "Project data bucket ARN."
  value       = aws_s3_bucket.data_lake.arn
}
output "data_access_policy_arn" {
  description = "Scoped data access policy ARN."
  value       = aws_iam_policy.data_access.arn
}
