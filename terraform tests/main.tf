terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

# Test EC2 instances
resource "aws_instance" "test_t3_micro" {
  ami           = "ami-0c7217cdde317cfec"
  instance_type = "t3.micro"

  tags = {
    Name = "Test T3 Micro"
  }
}

resource "aws_instance" "test_t3_medium" {
  ami           = "ami-0c7217cdde317cfec"
  instance_type = "t3.medium"

  tags = {
    Name = "Test T3 Medium"
  }
}

# Test S3 bucket
resource "aws_s3_bucket" "test_bucket" {
  bucket = var.bucket_name

  tags = {
    Name        = "Test Bucket"
    Environment = "Dev"
  }
}

# Test multiple instances of same type
resource "aws_instance" "test_t3_micro_2" {
  ami           = "ami-0c7217cdde317cfec"
  instance_type = "t3.micro"

  tags = {
    Name = "Test T3 Micro 2"
  }
}