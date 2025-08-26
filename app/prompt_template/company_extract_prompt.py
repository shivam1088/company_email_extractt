"""
Prompt templates for company info extraction (Class-based)
"""

class CompanyInfoPrompt:
    def __init__(self):
        # You can add settings here (like strict JSON output, language, etc.)
        self.description = "Prompt builder for extracting company information from emails"

    def build_prompt(self, email_text: str) -> str:
        """
        Build a prompt for extracting company information from an email.
        
        Args:
            email_text (str): Raw email text

        Returns:
            str: Formatted prompt for the model
        """
        return f"""
        You are an intelligent assistant that extracts company information from emails.

        Task:
        - Identify the company name
        - Extract company-related details (like description, website, address, or role mentioned)
        - Respond strictly in JSON format with the following keys:
          {{
            "company_name": "...",
            "company_details": "..."
          }}

        Email Content:
        {email_text}
        """


company_extract = CompanyInfoPrompt()
