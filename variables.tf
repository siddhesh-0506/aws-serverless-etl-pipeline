variable "region" {
  default = "us-east-1"
}

variable "raw_bucket_name" {
  description = "Raw S3 bucket"
  type        = string
}

variable "processed_bucket_name" {
  description = "Processed S3 bucket"
  type        = string
}