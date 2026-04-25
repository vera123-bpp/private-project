import json
import os

def load_pricing_table(pricing_file_path):
    """
    Loads the pricing table from a JSON file.

    Args:
        pricing_file_path (str): Path to the pricing JSON file

    Returns:
        dict: Pricing map
    """
    if not os.path.exists(pricing_file_path):
        raise FileNotFoundError(f"Pricing file not found: {pricing_file_path}")

    with open(pricing_file_path, 'r') as f:
        return json.load(f)

def calculate_cost(resources, pricing_table):
    """
    Calculates the monthly cost for the given resources.

    Args:
        resources (list): List of resource dicts with 'type' and 'count'
        pricing_table (dict): Pricing map

    Returns:
        float: Total monthly cost
    """
    total_cost = 0.0
    for resource in resources:
        resource_type = resource['type']
        count = resource['count']
        if resource_type in pricing_table:
            cost_per_unit = pricing_table[resource_type]
            total_cost += cost_per_unit * count
        else:
            # Unknown resource type, skip or log
            print(f"Warning: Unknown resource type {resource_type}, skipping cost calculation")

    return total_cost

def calculate_cost_delta(before_resources, after_resources, pricing_table):
    """
    Calculates the cost delta between before and after states.

    For MVP, since we don't have before state, just return the cost of after resources.

    Args:
        before_resources (list): Resources before change
        after_resources (list): Resources after change
        pricing_table (dict): Pricing map

    Returns:
        dict: Cost information with total and delta
    """
    # For MVP, assume before is empty
    after_cost = calculate_cost(after_resources, pricing_table)
    before_cost = 0.0  # Assume no cost before

    delta = after_cost - before_cost

    return {
        "before_cost": before_cost,
        "after_cost": after_cost,
        "delta": delta
    }