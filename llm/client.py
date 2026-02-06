"""
LLM Client Module
Handles all interactions with the OpenAI API.
This is a shared utility used by agents that need LLM capabilities.
"""

import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class LLMClient:
    """
    Wrapper for OpenAI API calls.
    Responsibilities:
    - Load API key from environment
    - Send prompts to LLM
    - Return response text
    - Handle API errors
    """
    
    def __init__(self):
        """Initialize the OpenAI client with API key from environment."""
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY not found in environment. "
                "Please set it in your .env file."
            )
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-4o-mini"  # Cost-effective model for this use case
    
    def call_llm(self, prompt: str, temperature: float = 0.7) -> str:
        """
        Send a prompt to the LLM and return the response.
        
        Args:
            prompt: The prompt to send to the LLM
            temperature: Controls randomness (0.0 = deterministic, 1.0 = creative)
        
        Returns:
            The LLM's response as a string
        
        Raises:
            Exception: If the API call fails
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant."},
                    {"role": "user", "content": prompt}
                ],
                temperature=temperature
            )
            return response.choices[0].message.content.strip()
        
        except Exception as e:
            raise Exception(f"LLM API call failed: {str(e)}")


# Singleton instance for reuse across agents
llm_client = LLMClient()
