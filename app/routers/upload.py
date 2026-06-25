from fastapi import APIRouter,UploadFile,File,Depends,HTTPException,Form,Header
from pydantic import BaseModel
from app.background.task import extract_the_file
from typing import List
import logging
from app.core.security import verify_hmac

logging.basicConfig(level=logging.INFO) 
logger=logging.getLogger(__name__)


router=APIRouter(tags=["upload"])

# @router.post('/upload')
# async def upload(
#     token_data=Depends(verify_hmac),
#     enquiryId: str = Form(...),
#     documentType: str = Form(...),
#     documentName: str = Form(...),
#     description: str = Form(...),
#     # files: List[UploadFile] = File(...),
#     # fileID: int = Form(...),
#     # files: List[UploadFile] = File(...)
#     # file:UploadFile=File(...)
    
# ):
        
#         task_id=[]
#         payload = {
#         "enquiryId": enquiryId,
#         "documentType": documentType,
#         "documentName": documentName,
#         "description": description,
#         "fileID": token_data["fileID"],
#     }

#         # for file in files:
#         if True:
            
#             content=await token_data["file"].read()

#             task=extract_the_file.delay(
#                    file_path=content,
#                    payload=payload
#             )

#             task_id.append(task.id)

#         # logger.info(f"the task id is : {task_id}")
        

#         return {"status":True,"message":"File Upload Sucess"}


# test with hmac

# @router.post('/upload')
# async def upload(
#     enquiryId: str = Form(...),
#     documentType: str = Form(...),
#     documentName: str = Form(...),
#     description: str = Form(...),
#     file: UploadFile = File(...),

#     x_signature: str = Header(...),
#     x_timestamp: str = Header(...),
#     x_fileid: str = Header(...)
# ):

#     file_bytes = await file.read()

#     token_data = verify_hmac(
#         file_bytes=file_bytes,
#         x_signature=x_signature,
#         x_timestamp=x_timestamp,
#         x_fileid=x_fileid
#     )

#     payload = {
#         "enquiryId": enquiryId,
#         "documentType": documentType,
#         "documentName": documentName,
#         "description": description,
#         "fileID": token_data["fileID"],
#     }

#     task = extract_the_file.delay(
#         file_path=file_bytes,
#         payload=payload
#     )

#     return {
#         "status": True,
#         "message": "File Upload Success"
#     }

#tester1.
@router.post('/upload')
async def upload(
    enquiryId: str = Form(...),
    documentType: str = Form(...),
    documentName: str = Form(...),
    description: str = Form(...),
    file: UploadFile = File(...),
    fileID: str = Form(...),
    x_signature: str = Header(...),
    x_timestamp: str = Header(...),
    x_fileid: str = Header(...)
):

    file_bytes = await file.read()

    token_data = verify_hmac(
        file_bytes=file_bytes,
        x_signature=x_signature,
        x_timestamp=x_timestamp,
        x_fileid=x_fileid
    )

    payload = {
        "enquiryId": enquiryId,
        "documentType": documentType,
        "documentName": documentName,
        "description": description,
        "fileID": fileID,
    }

    task = extract_the_file.delay(
        file_path=file_bytes,
        payload=payload
    )

    return {
        "status": True,
        "message": "File Upload Success"
    }