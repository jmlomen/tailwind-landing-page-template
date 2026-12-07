resource "aws_cloudwatch_log_group" "gold_transform" {
  name              = "/aws/lambda/tailwind-skinkandy-gold-transform"
  retention_in_days = 7
}

resource "aws_lambda_function" "gold_transform" {
  function_name = "tailwind-skinkandy-gold-transform"
  role          = var.lambda_execution_role_arn
  handler       = "gold_events.handler"
  runtime       = "python3.12"
  s3_bucket     = aws_s3_bucket.lambda_artifacts.id
  s3_key        = var.lambda_package_s3_key
  timeout       = 60
  memory_size   = 512

  environment {
    variables = {
      SKINKANDY_GOLD_BUCKET = aws_s3_bucket.skinkandy_test_data.id
    }
  }

  depends_on = [aws_cloudwatch_log_group.gold_transform]
}

resource "aws_lambda_permission" "gold_transform_from_s3" {
  statement_id  = "AllowSkinkandyBronzeS3Invoke"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.gold_transform.function_name
  principal     = "s3.amazonaws.com"
  source_arn    = aws_s3_bucket.skinkandy_test_data.arn
}

resource "aws_s3_bucket_notification" "skinkandy_gold_transform" {
  bucket = aws_s3_bucket.skinkandy_test_data.id

  lambda_function {
    lambda_function_arn = aws_lambda_function.gold_transform.arn
    events              = ["s3:ObjectCreated:*"]
    filter_prefix       = "skinkandy-test-data/bronze/latest/"
    filter_suffix       = ".jsonl"
  }

  depends_on = [aws_lambda_permission.gold_transform_from_s3]
}
