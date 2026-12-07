output "vpc_id" {
  description = "ID of the application VPC."
  value       = aws_vpc.application.id
}

output "public_subnet_ids" {
  description = "Public subnet IDs, one in each of the selected Availability Zones."
  value       = [for az in local.selected_azs : aws_subnet.public[az].id]
}

output "availability_zones" {
  description = "The two Availability Zones used by the public subnets."
  value       = local.selected_azs
}

output "app_url" {
  description = "Public HTTP URL for the Next.js application."
  value       = "http://${aws_lb.nextjs.dns_name}"
}

output "ecr_repository_url" {
  description = "URL of the application's ECR repository."
  value       = aws_ecr_repository.nextjs.repository_url
}

output "lambda_artifact_bucket_name" {
  description = "S3 bucket used to store Python API Lambda packages."
  value       = aws_s3_bucket.lambda_artifacts.id
}

output "skinkandy_test_data_bucket_name" {
  description = "S3 bucket used to store generated Skinkandy sales test data."
  value       = aws_s3_bucket.skinkandy_test_data.id
}

output "lambda_function_name" {
  description = "Name of the deployed Python API Lambda function."
  value       = aws_lambda_function.python_api.function_name
}

output "lambda_function_arn" {
  description = "ARN of the deployed Python API Lambda function."
  value       = aws_lambda_function.python_api.arn
}
