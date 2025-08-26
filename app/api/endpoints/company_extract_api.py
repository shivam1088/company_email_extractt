
# import os
# import logging
# import google.generativeai as genai
# from fastapi import FastAPI, UploadFile, File ,HTTPException
# from fastapi.responses import JSONResponse

# # Setup logging
# logging.basicConfig(level=logging.INFO)
# logger = logging.getLogger("email_api")

# # Initialize FastAPI

# app = FastAPI(title="Email Company Info Extractor")

# # Gemini API Key 

# GEMINI_API_KEY = "AIzaSyADTag2kQ4YDA_oA2Siw9DdY60Ffrtrusc"

# genai.configure(api_key=GEMINI_API_KEY)

# # Gemini model

# model = genai.GenerativeModel("gemini-1.5-flash")

# @app.post("/extract-company-info/")
# async def extract_company_info(file: UploadFile = File(...)):
#     try:
#         # Save uploaded file temporarily
#         contents = await file.read()
#         email_text = contents.decode("utf-8",errors="ignore")

#         logger.info(f"Upload file: {file.filename}, size: {len(email_text)} chars ")

#         # Prepare prompt

#         prompt = f"""
#         Extract company information from the following email text.
#         Provide JSON output with keys: company_name, company_details.

#         Email Content:
#         {email_text}
#         """

#         # Send request to Gemini

#         response = model.generate_content(prompt)

#         return JSONResponse(content={"result": response.text})
    
#     except Exception as e:
#         logger.error(f"Error while processing file : {e}")
#         raise HTTPException(status_code==500 , detail=str(e))



# import os
# import logging
# import google.generativeai as genai
# from fastapi import FastAPI, UploadFile, File, HTTPException
# from fastapi.responses import JSONResponse
# from app.core.config_dev import settings
# from fastapi import APIRouter
# from app.prompt_template import company_extract
# from app.models import company_extract_model

# # Setup logging
# logging.basicConfig(level=logging.INFO)
# logger = logging.getLogger("app_logger")

# # Initialize FastAPI
# router =APIRouter()


# # Gemini API Key
# # GEMINI_API_KEY = "AIzaSyADTag2kQ4YDA_oA2Siw9DdY60Ffrtrusc"
# GEMINI_API_KEY= settings.GEMINI_API_KEY
# genai.configure(api_key=GEMINI_API_KEY)

# # Gemini model
# GEMINI_MODEL_NAME = settings.GEMINI_MODEL_NAME
# model = genai.GenerativeModel(GEMINI_MODEL_NAME)

# @router.post("/extract-company-info/")
# async def extract_company_info(file: UploadFile = File(...)):
#     try:
#         # Save uploaded file temporarily
#         contents = await file.read()
#         email_text = contents.decode("utf-8", errors="ignore")

#         logger.info(f"Uploaded file: {file.filename}, size: {len(email_text)} chars")

  
#         response = company_extract_model.company_extract_agent.company_extractor(email_text)

#         return JSONResponse(content={"result": response.text})

#     except Exception as e:
#         logger.error(f"Error while processing file: {e}")
#         raise HTTPException(status_code=500, detail=str(e))


import logging
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from app.models import company_extract_model
from app.api.dependencies.utils import clean_content

logger = logging.getLogger("app_logger")
router = APIRouter()

@router.post("/extract-company-info/")
async def extract_company_info(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        email_text = contents.decode("utf-8", errors="ignore")

        logger.info(f"Uploaded file: {file.filename}, size: {len(email_text)} chars")

        response = company_extract_model.company_extract_agent.company_extractor(email_text)

        data= clean_content.extract_json(response)

        return JSONResponse(content={"result": data})  # ✅ return plain text string

    except Exception as e:
        logger.error(f"Error while processing file: {e}")
        raise HTTPException(status_code=500, detail=str(e))
