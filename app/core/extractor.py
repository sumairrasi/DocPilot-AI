# this funcition is used to extract the text from the image 

import base64
import io
import requests
from pdf2image import convert_from_bytes
import logging
from app.core.model import url
from app.db.mongo import db
from app.core.verification import validate_document
from app.core.utils import pil_to_base64
import os

logging.basicConfig(level=logging.INFO) 
logger=logging.getLogger(__name__)

data=None

# def pil_to_base64(img):
#     buffer = io.BytesIO()
#     img.save(buffer, format="PNG")
#     return base64.b64encode(buffer.getvalue()).decode("utf-8")


def extract_text_from_pil_image(img):
    image_b64 = pil_to_base64(img)

    

    payload = {
        "model": "Qwen/Qwen2.5-VL-7B-Instruct-AWQ",
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": """
You are an OCR expert. Extract everything shown in the image without missing anything.


IMPORTANT RULES:
- Numbers must be copied exactly. Do NOT guess.
- Dates (DOB) must be extracted exactly as written
- Name must be copy as same in english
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
    # logger.info(f"the result of qwene: {response.json()}")
    return response.json()["choices"][0]["message"]["content"][:8000]


# def extract_text_from_pdf(content,payload,limit=5):
#     images = convert_from_bytes(content, dpi=200)


#     # full_text = ""
#     for page,img in enumerate(images):
#         if page >= limit:
#             break
#         page_number=page+1

#         if img.mode not in ("RGB", "RGBA"):
#             img = img.convert("RGB")

#         page_text = extract_text_from_pil_image(img)

#         #validate document on first page 
#         if page_number==1: 
#             data=validate_document(img=img,document_type=payload.get('documentType'))
#             logger.info(f"the validation data {data}")


        


#         #add to mongo db 

#         # db.insertOne(
#         #     {
#         #         file_id:payload.fileID,
#         #         enquirey_id:payload.enquiryId,
#         #         document_name:payload.documentName,
#         #         document_type:payload.documentType
#         #         page_number:page_number,
#         #         image_path:,
#         #         text:page_text
#         #     }

#         # )
#         # saving_path=f"app/data/images/{payload.fileID}/{payload.documentName}_{page_number}"


#         #save the image

#         folder = f"data/images/{payload.get('fileID')}"
#         os.makedirs(folder, exist_ok=True)
#         saving_path = f"{folder}/{payload.get('documentName')}_{page_number}.png"
#         # img.save(saving_path)
#         #save the image fully
#         try:
#             # Using with-statement ensures full write & auto-close
#             with open(saving_path, 'wb') as f:
#                 img.save(f)
#             logger.info(f"File saved: {saving_path}")
#         except Exception as e:
#             logger.error(f"Failed to save image {page_number}: {e}")

#         logger.info(f"file is saved in the path {saving_path}")

#         #add it in mongo 
        
#         db.documents.insert_one(
#     {
#         "file_id": payload.get('fileID'),
#         "enquiry_id": payload.get('enquiryId'),
#         "document_name": payload.get('documentName'),
#         "document_type": payload.get('documentType'),
#         "page_number": page_number,
#         "image_path": saving_path,
#         "text": page_text
#     }
# )
#         logger.info(f"it is saved in the mongo ")
#         # varifies the document is correct_docment by provided



#     return data
def extract_text_from_pdf(content, payload, limit=5):
    images = convert_from_bytes(content, dpi=200)
    data = None  # store first page validation

    folder = f"data/images/{payload.get('fileID')}"
    os.makedirs(folder, exist_ok=True)

    for page, img in enumerate(images):
        if page >= limit:
            break
        page_number = page + 1

        if img.mode not in ("RGB", "RGBA"):
            img = img.convert("RGB")

        page_text = extract_text_from_pil_image(img)

        # Validate document on first page
        if page_number == 1:
            data = validate_document(img=img, document_type=payload.get('documentType'))
            logger.info(f"Validation data: {data}")

        # Save image
        saving_path = f"{folder}/{payload.get('documentName')}_{page_number}.png"
        try:
            img.save(saving_path)  # save directly
            logger.info(f"File saved: {saving_path}")
        except Exception as e:
            logger.error(f"Failed to save image {page_number}: {e}")

        # Insert into MongoDB
        db.documents.insert_one({
            "file_id": payload.get('fileID'),
            "enquiry_id": payload.get('enquiryId'),
            "document_name": payload.get('documentName'),
            "document_type": payload.get('documentType'),
            "page_number": page_number,
            "image_path": saving_path,
            "text": page_text
        })
        logger.info(f"Page {page_number} saved in MongoDB")

    return data