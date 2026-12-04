variable "name_prefix" {
  description = "Prefix used to name the VPC resources."
  type        = string
  default     = "tailwind-landing-page"
}

variable "aws_region" {
  description = "AWS region used for the application resources."
  type        = string
  default     = "ap-southeast-2"
}

variable "app_name" {
  description = "Name used for the ECS application resources."
  type        = string
  default     = "simple-next"
}

variable "image_tag" {
  description = "Container image tag to deploy."
  type        = string
  default     = "bootstrap"
}

variable "lambda_artifact_bucket" {
  description = "S3 bucket containing the Python API Lambda deployment package."
  type        = string
  default     = "tailwind-landing-page-lambda-artifacts-715831355634"
}

variable "lambda_package_s3_key" {
  description = "S3 object key for the Python API Lambda deployment package."
  type        = string

  validation {
    condition     = length(trimspace(var.lambda_package_s3_key)) > 0
    error_message = "A non-empty S3 object key for the Lambda package is required."
  }
}

variable "lambda_execution_role_arn" {
  description = "ARN of the Lambda execution role managed by the infrastructure bootstrap project."
  type        = string

  validation {
    condition     = length(trimspace(var.lambda_execution_role_arn)) > 0
    error_message = "A non-empty Lambda execution role ARN is required."
  }
}

variable "lambda_function_name" {
  description = "Name of the Python API Lambda function."
  type        = string
  default     = "tailwind-python-api"
}

variable "desired_count" {
  description = "Number of ECS tasks to run."
  type        = number
  default     = 1
}


variable "vpc_cidr" {
  description = "IPv4 CIDR range for the application VPC."
  type        = string
  default     = "10.20.0.0/16"
}
