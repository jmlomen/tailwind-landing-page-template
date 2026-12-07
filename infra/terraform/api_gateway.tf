resource "aws_apigatewayv2_api" "python_api" {
  name          = "${var.lambda_function_name}-http"
  protocol_type = "HTTP"

  cors_configuration {
    allow_origins = [
      "http://${aws_lb.nextjs.dns_name}",
      "http://localhost:3000",
    ]
    allow_methods = ["GET"]
    allow_headers = ["content-type"]
    max_age       = 300
  }
}

resource "aws_apigatewayv2_integration" "python_api" {
  api_id                 = aws_apigatewayv2_api.python_api.id
  integration_type       = "AWS_PROXY"
  integration_method     = "POST"
  integration_uri        = aws_lambda_function.python_api.invoke_arn
  payload_format_version = "2.0"
}

resource "aws_apigatewayv2_route" "python_api" {
  api_id    = aws_apigatewayv2_api.python_api.id
  route_key = "$default"
  target    = "integrations/${aws_apigatewayv2_integration.python_api.id}"
}

resource "aws_apigatewayv2_stage" "python_api" {
  api_id      = aws_apigatewayv2_api.python_api.id
  name        = "$default"
  auto_deploy = true

  depends_on = [aws_apigatewayv2_route.python_api]
}

resource "aws_lambda_permission" "api_gateway" {
  statement_id  = "AllowHttpApiInvoke"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.python_api.function_name
  principal     = "apigateway.amazonaws.com"
  source_arn    = "${aws_apigatewayv2_api.python_api.execution_arn}/*/*"
}
