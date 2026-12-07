resource "aws_s3_bucket" "skinkandy_test_data" {
  bucket = "tailwind-landing-page-skinkandy-data-715831355634"
}

resource "aws_s3_bucket_public_access_block" "skinkandy_test_data" {
  bucket = aws_s3_bucket.skinkandy_test_data.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_server_side_encryption_configuration" "skinkandy_test_data" {
  bucket = aws_s3_bucket.skinkandy_test_data.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}
