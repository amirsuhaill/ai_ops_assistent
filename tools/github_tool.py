"""
GitHub Tool Module
Handles all interactions with the GitHub API.
No LLM logic - pure API integration.
"""

import os
import requests
from typing import List, Dict, Optional


class GitHubTool:
    """
    GitHub API integration for searching repositories.
    Uses GitHub REST API v3.
    """
    
    BASE_URL = "https://api.github.com"
    
    @staticmethod
    def search_repos(
        query: str,
        sort: str = "stars",
        limit: int = 5
    ) -> List[Dict[str, any]]:
        """
        Search GitHub repositories.
        
        Args:
            query: Search query (e.g., "python", "machine learning")
            sort: Sort criteria (stars, forks, updated)
            limit: Maximum number of results to return
        
        Returns:
            List of repositories with name, stars, description, url
        
        Example:
            repos = GitHubTool.search_repos("python", sort="stars", limit=5)
        """
        try:
            # Build API request
            url = f"{GitHubTool.BASE_URL}/search/repositories"
            headers = {
                "Accept": "application/vnd.github.v3+json"
            }
            
            # Add GitHub token if available (for higher rate limits)
            github_token = os.getenv("GITHUB_TOKEN")
            if github_token:
                headers["Authorization"] = f"token {github_token}"
            
            params = {
                "q": query,
                "sort": sort,
                "order": "desc",
                "per_page": limit
            }
            
            # Make API request
            response = requests.get(url, headers=headers, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            # Extract relevant information
            repos = []
            for item in data.get("items", [])[:limit]:
                repos.append({
                    "name": item.get("full_name", "Unknown"),
                    "stars": item.get("stargazers_count", 0),
                    "description": item.get("description", "No description"),
                    "url": item.get("html_url", ""),
                    "language": item.get("language", "Unknown")
                })
            
            return repos
        
        except requests.exceptions.RequestException as e:
            # Return error information instead of raising
            # This allows partial results in the final response
            return [{
                "error": f"GitHub API request failed: {str(e)}",
                "query": query
            }]
        
        except Exception as e:
            return [{
                "error": f"Unexpected error in GitHub tool: {str(e)}",
                "query": query
            }]
