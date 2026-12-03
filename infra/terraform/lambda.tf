resource "aws_cloudwatch_log_group" "lambda" {
  name              = "/aws/lambda/${var.lambda_function_name}"
  retention_in_days = 7
}

resource "aws_lambda_function" "python_api" {
  function_name = var.lambda_function_name
  role          = var.lambda_execution_role_arn
  handler       = "sites.handler"
  runtime       = "python3.12"
  s3_bucket     = aws_s3_bucket.lambda_artifacts.id
  s3_key        = var.lambda_package_s3_key
  timeout       = 30
  memory_size   = 256

  depends_on = [aws_cloudwatch_log_group.lambda]
}

removed {
  from = aws_iam_role.lambda_execution

  lifecycle {
    destroy = false
  }
}

removed {
  from = aws_iam_role_policy_attachment.lambda_basic_execution

  lifecycle {
    destroy = false
  }
}
