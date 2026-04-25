import json
import os

def parse_terraform_plan(plan_file_path):
    """
    Parses a Terraform plan JSON file and extracts resources being created or changed.

    Args:
        plan_file_path (str): Path to the plan.json file

    Returns:
        list: List of dicts with 'type' and 'count' for each resource type
    """
    if not os.path.exists(plan_file_path):
        raise FileNotFoundError(f"Plan file not found: {plan_file_path}")

    with open(plan_file_path, 'r') as f:
        plan = json.load(f)

    resources = {}

    # Check resource_changes for planned changes
    if 'resource_changes' in plan:
        for change in plan['resource_changes']:
            if change.get('change', {}).get('actions') and 'create' in change['change']['actions']:
                resource_type = change['type']
                if resource_type not in resources:
                    resources[resource_type] = 0
                resources[resource_type] += 1

    # Also check planned_values for all resources
    if 'planned_values' in plan and 'root_module' in plan['planned_values']:
        for resource in plan['planned_values']['root_module'].get('resources', []):
            resource_type = resource['type']
            if resource_type not in resources:
                resources[resource_type] = 0
            resources[resource_type] += 1

    # Convert to the expected format
    result = []
    for resource_type, count in resources.items():
        result.append({"type": resource_type, "count": count})

    return result