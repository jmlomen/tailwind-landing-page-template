resource "aws_glue_catalog_database" "skinkandy_analytics" {
  name = "skinkandy_analytics"
}

resource "aws_glue_catalog_table" "gold_events" {
  name          = "gold_events"
  database_name = aws_glue_catalog_database.skinkandy_analytics.name
  table_type    = "EXTERNAL_TABLE"

  parameters = {
    EXTERNAL       = "TRUE"
    classification = "json"
  }

  storage_descriptor {
    location      = "s3://${aws_s3_bucket.skinkandy_test_data.id}/skinkandy-test-data/gold/latest/"
    input_format  = "org.apache.hadoop.mapred.TextInputFormat"
    output_format = "org.apache.hadoop.hive.ql.io.HiveIgnoreKeyTextOutputFormat"

    ser_de_info {
      name                  = "OpenXJsonSerDe"
      serialization_library = "org.openx.data.jsonserde.JsonSerDe"

      parameters = {
        "case.insensitive"      = "false"
        "ignore.malformed.json" = "false"
      }
    }

    columns {
      name = "event_id"
      type = "string"
    }

    columns {
      name = "event_type"
      type = "string"
    }

    columns {
      name = "event_timestamp"
      type = "string"
    }

    columns {
      name = "event_date"
      type = "date"
    }

    columns {
      name = "store_id"
      type = "string"
    }

    columns {
      name = "product_id"
      type = "string"
    }

    columns {
      name = "quantity"
      type = "int"
    }

    columns {
      name = "amount"
      type = "decimal(12,2)"
    }
  }
}

resource "aws_athena_workgroup" "skinkandy_analytics" {
  name = "skinkandy-analytics"

  configuration {
    enforce_workgroup_configuration    = true
    publish_cloudwatch_metrics_enabled = true

    result_configuration {
      output_location = "s3://${aws_s3_bucket.skinkandy_test_data.id}/skinkandy-test-data/athena-results/"

      encryption_configuration {
        encryption_option = "SSE_S3"
      }
    }
  }
}

output "skinkandy_athena_database" {
  description = "Glue database containing curated Skinkandy analytics tables."
  value       = aws_glue_catalog_database.skinkandy_analytics.name
}

output "skinkandy_athena_table" {
  description = "Athena table containing curated Gold sales events."
  value       = "${aws_glue_catalog_database.skinkandy_analytics.name}.${aws_glue_catalog_table.gold_events.name}"
}

output "skinkandy_athena_workgroup" {
  description = "Athena workgroup configured for Skinkandy analytics queries."
  value       = aws_athena_workgroup.skinkandy_analytics.name
}
