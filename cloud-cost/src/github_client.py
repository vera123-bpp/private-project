import os
import requests

def post_pr_comment(cost_info, pr_number=None, repo=None, token=None):
    """
    Posts a cost comment to a GitHub PR.

    Args:
        cost_info (dict): Cost information from cost_engine
        pr_number (str): PR number (from env or param)
        repo (str): Repository (from env or param)
        token (str): GitHub token (from env or param)
    """
    # Get from environment if not provided
    if not token:
        token = os.getenv('GITHUB_TOKEN')
    if not repo:
        repo = os.getenv('GITHUB_REPOSITORY')
    if not pr_number:
        pr_number = os.getenv('PR_NUMBER') or os.getenv('GITHUB_EVENT_NUMBER')

    if not all([token, repo, pr_number]):
        print("Missing GitHub credentials. Skipping PR comment.")
        return

    # Format the comment
    comment_body = format_cost_comment(cost_info)

    # GitHub API URL
    url = f"https://api.github.com/repos/{repo}/issues/{pr_number}/comments"

    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json"
    }

    data = {
        "body": comment_body
    }

    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 201:
        print("PR comment posted successfully")
    else:
        print(f"Failed to post PR comment: {response.status_code} - {response.text}")

def format_cost_comment(cost_info):
    """
    Formats the cost information into a nice PR comment.

    Args:
        cost_info (dict): Cost information

    Returns:
        str: Formatted comment
    """
    before = cost_info['before_cost']
    after = cost_info['after_cost']
    delta = cost_info['delta']

    comment = f"""
## 💰 Cloud Cost Impact

**Monthly Cost Estimate:**

- Before: ${before:.2f}
- After: ${after:.2f}
- **Delta: ${delta:.2f}**

*This is an automated cost estimate based on AWS pricing. Please verify with actual usage.*
"""

    return comment.strip()