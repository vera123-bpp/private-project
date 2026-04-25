# Cloud Cost PR Commenter

Automatically comments on pull requests with cost estimates for infrastructure changes in Terraform.

## What it does

This tool analyzes Terraform plans in pull requests and posts comments with monthly cost estimates for AWS resources being added or modified.

## How to install

1. Copy the `.github/workflows/cost.yml` to your repository
2. Ensure your repository has Terraform files (`.tf` files)
3. The workflow will automatically run on PRs that modify `.tf` files

## Requirements

- Python 3.9+
- Terraform
- GitHub repository with Actions enabled

## Example PR Comment

```
## 💰 Cloud Cost Impact

**Monthly Cost Estimate:**

- Before: $0.00
- After: $60.02
- **Delta: +$60.02**

*This is an automated cost estimate based on AWS pricing. Please verify with actual usage.*
```

## Local Development

To run locally:

1. Install dependencies: `pip install -r requirements.txt`
2. Ensure Terraform is installed
3. Run `python src/main.py` in a directory with `.tf` files

The script will generate a Terraform plan and post cost estimates.