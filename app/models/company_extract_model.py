
"""
Resume Extraction Module

This module defines an agent for extracting information from resumes using the CrewAI framework
and Google's Gemini AI model. It includes functionality for initializing the AI model, parsing
resume text, and extracting relevant details.

Key components:
- Resumer_Extractor_Agent: Main class for handling resume information extraction
- LLM initialization using Google's Gemini AI
- CrewAI setup for task execution
- Logging for tracking the extraction process

Dependencies:
- crewai for agent and task management
- langchain_google_genai for interacting with Google's Gemini AI
- logging for application logging
- app.core for settings and logging configuration
"""

# # Python code to define the agents for performing the tasks.
# import json

# # We are using Google Gemini AI
# # from langchain_google_genai import ChatGoogleGenerativeAI

# import os
# from datetime import datetime
# import logging
# import google.generativeai as genai

# from app.core import settings
# from app.prompt_template import company_extract
# from app.core import log
# GEMINI_API_KEY = settings.GEMINI_API_KEY
# GEMINI_MODEL_NAME = settings.GEMINI_MODEL_NAME
# logger = logging.getLogger("app_logger")


# class Company_Extractor_Agent:
#     """
#     A class for extracting information from resumes using AI.

#     This class initializes the AI model and provides methods for parsing resume text.
#     """

#     def __init__(self) -> None:
#         pass

#     def initialize(self) -> None:
#         """
#         Initialize the LLM model with the specified temperature.

#         Args:
#             temperature (float): The temperature setting for the AI model.

#         Raises:
#             ValueError: If LLM configuration fails.
#         """
#         try:
#             self.llm = genai(model=GEMINI_MODEL_NAME,
#                                 verbose=False,
                                
#                                 gemini_api_key=GEMINI_API_KEY)
#         except Exception as e:
#             logger.error("Failed to initialize LLM Models")
#             raise ValueError("LLM Configuration failed")
        
#     def company_extractor(self, email_text):
#         """
#         Parse the given resume text and extract relevant information.

#         Args:
#             resume_text (str): The raw text from the resume.
#             temperature (float): The temperature setting for the AI model.

#         Returns:
#             str: JSON string containing extracted resume details.

#         Raises:
#             Exception: If the agent fails to extract data.
#         """
#         self.initialize()
#         try:
#             current_date = datetime.now().strftime('%Y-%m-%d')
#             prompt = company_extract.build_prompt()
#             input_data= {"email_text":email_text}

#             # Create the LangChain chain
#             chain = prompt | self.llm

#             output = chain.invoke(input_data)
#             # Invoke LLM for summarization
            
#             logger.info(f"Output: {output.content}")
#             return output.content

#         except Exception as e:
#             logger.error(f"Failed to extract resume data: {e}")
#             raise Exception("Agent Failed to extract data")



# # Initialize the agent
# company_extract_agent = Company_Extractor_Agent()



import logging
from datetime import datetime
import google.generativeai as genai
from app.core import settings
from app.prompt_template import company_extract
from app.api.dependencies.utils import clean_content

logger = logging.getLogger("app_logger")

GEMINI_API_KEY = settings.GEMINI_API_KEY
GEMINI_MODEL_NAME = settings.GEMINI_MODEL_NAME


class CompanyExtractorAgent:
    """
    A class for extracting company information from emails using Gemini.
    """

    def __init__(self):
        # Configure Gemini once
        genai.configure(api_key=GEMINI_API_KEY)
        self.llm = genai.GenerativeModel(GEMINI_MODEL_NAME)

    def company_extractor(self, email_text: str) -> str:
        """
        Extract company info from an email.
        """
        try:
            current_date = datetime.now().strftime('%Y-%m-%d')
            prompt = company_extract.build_prompt(email_text)

            response = self.llm.generate_content(prompt)

            logger.info(f"Output: {response.text}")
            return response.text  # <-- return clean text
        except Exception as e:
            logger.error(f"Failed to extract company data: {e}")
            raise Exception("Agent failed to extract data")


# Initialize global agent
company_extract_agent = CompanyExtractorAgent()
