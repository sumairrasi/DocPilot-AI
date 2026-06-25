from app.core.model import llm,url

from app.core.utils import pil_to_base64
import requests
import logging
import json

logging.basicConfig(level=logging.INFO) 
logger=logging.getLogger(__name__)


def validate_image_document(img,document_type):
    image_b64 = pil_to_base64(img)

    

    payload = {
    "model": "Qwen/Qwen2.5-VL-7B-Instruct-AWQ",
    "messages": [
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": f"""
You are an expert in document validation.

You will receive:
1. An image of a document
2. An expected document type: {document_type}

Task:

Step 1:
Identify the actual document type from the image.

Possible document types:
- Passport
- Emirates_ID
- Trade_License
- Ejari
- VAT_Certificate
- Other

Step 2:
Compare the detected document type with the expected document type.


Example:
Expected: Emirates ID
Detected: Trade License
Result: False

Expected: Trade License
Detected: Trade License
Result: True

Document indicators:

Passport:
- Word "Passport"
- MRZ with <<<<<<

Emirates_ID:
- "Emirates ID"
- ID number starting with 784

Trade_License:
- "Trade License"
- License Number
- Issue Date
- Activity
- Shareholder

Ejari:
- "Ejari"
- Ejari Number
- Tenancy Contract

VAT_Certificate:
- "VAT"
- Tax Registration Number (TRN)

If unsure → return False.

Return ONLY JSON:

{{
 "detected_document_type": "document name",
 "result": true or false,
 "reason": "short explanation"
}}

Rule:
Return True ONLY if detected document and document_type is same .
Return False if they are different.

"""

                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/png;base64,{image_b64}"
                    }
                }
            ]
        }
    ],
}

    response = requests.post(url, json=payload)
    logger.info(f"the result of qwene: {response.json()}")
    return response.json()["choices"][0]["message"]["content"][:8000]


# validation code 

def validate_document(img,document_type):


    result=validate_image_document(img,document_type)
    content = result.replace("```json", "").replace("```", "").strip()

    data = json.loads(content)

    

    return data
