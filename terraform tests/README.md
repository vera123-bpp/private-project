# Terraform Test Repository

This repository contains test Terraform configurations for testing the Cloud Cost PR Commenter tool.

## Resources Included

- **2 x t3.micro EC2 instances** ($8 each = $16/month)
- **1 x t3.medium EC2 instance** ($30/month)
- **1 x S3 bucket** ($0.02/month)

**Total Expected Cost: $46.02/month**

## Usage

1. Initialize Terraform: `terraform init`
2. Plan the changes: `terraform plan`
3. Apply (optional): `terraform apply`

## Testing with Cloud Cost Tool

This repository is designed to test the cloud-cost-pr tool. When you create a PR with these Terraform files, the GitHub Action should automatically:

1. Run `terraform plan`
2. Parse the plan for resource changes
3. Calculate costs using the pricing table
4. Post a comment on the PR with cost estimates

Expected PR comment:
```
## 💰 Cloud Cost Impact

**Monthly Cost Estimate:**

- Before: $0.00
- After: $46.02
- **Delta: +$46.02**
```