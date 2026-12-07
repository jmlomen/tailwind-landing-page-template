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

  environment {
    variables = {
      SKINKANDY_DATA_BUCKET = aws_s3_bucket.skinkandy_test_data.id
      SKINKANDY_DATA_KEY    = "skinkandy-test-data/bronze/latest/sales.jsonl"
    }
  }

  depends_on = [aws_cloudwatch_log_group.lambda]
}
