 #!/usr/bin/env python3

import os
import subprocess
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from terraform_parser import parse_terraform_plan
from cost_engine import load_pricing_table, calculate_cost_delta
from github_client import post_pr_comment

def run_terraform_plan(terraform_dir):
    """
    Runs terraform plan and generates plan.json

    Args:
        terraform_dir (str): Directory containing terraform files
    """
    plan_file = "plan.binary"
    json_file = "plan.json"

    # Run terraform plan
    try:
        subprocess.run(["terraform", "init"], cwd=terraform_dir, check=True)
        subprocess.run(["terraform", "plan", "-out", plan_file], cwd=terraform_dir, check=True)
        subprocess.run(["terraform", "show", "-json", plan_file], cwd=terraform_dir,
                      stdout=open(os.path.join(terraform_dir, json_file), 'w'), check=True)
        print(f"Generated {json_file}")
    except subprocess.CalledProcessError as e:
        print(f"Terraform command failed: {e}")
        sys.exit(1)

def main():
    # Assume terraform files are in the workspace root or a subdirectory
    # For MVP, assume current directory or look for .tf files
    workspace_dir = Path(__file__).parent.parent.parent  # Go up to cloud-cost
    terraform_dir = workspace_dir  # Assume terraform files are in root

    # Check if there are .tf files
    tf_files = list(terraform_dir.glob("*.tf"))
    if not tf_files:
        print("No .tf files found. Please ensure Terraform files are in the workspace.")
        sys.exit(1)

    # Run terraform plan to generate plan.json
    run_terraform_plan(str(terraform_dir))

    # Paths
    plan_json_path = terraform_dir / "plan.json"
    pricing_path = workspace_dir / "pricing" / "aws.json"

    # Parse terraform plan
    resources = parse_terraform_plan(str(plan_json_path))
    print(f"Parsed resources: {resources}")

    # Load pricing
    pricing_table = load_pricing_table(str(pricing_path))

    # Calculate cost (for MVP, before is empty)
    cost_info = calculate_cost_delta([], resources, pricing_table)
    print(f"Cost info: {cost_info}")

    # Post to GitHub PR
    post_pr_comment(cost_info)

if __name__ == "__main__":
    main()