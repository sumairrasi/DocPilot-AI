
from app.background.worker import celery_app
from app.db.session import SessionLocal
from app.db.model import ValidateModel
from app.db.mongo import db
from app.core.extractor import extract_text_from_pdf
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@celery_app.task(bind=True)
def extract_the_file(self,payload, file_path):

    db = SessionLocal()

    try:
        # logger.info(file_path)

        # call teh extractor worker for ocr with  5 page 

        data=extract_text_from_pdf(content=file_path,payload=payload)

        


        val_object=ValidateModel(

           
                field_id = payload.get('fileID'),
                doc_type =payload.get('documentType'),
                doc_name= payload.get('documentName'),
                

                enquiry_id=payload.get('enquiryId'),
                description=payload.get('description'),
                validation_status = data.get("result"),
                status = "Validate"
        )
        db.add(val_object)
        db.commit()
        db.refresh(val_object)
      
        return {"status": "SUCCESS"}

    except Exception as e:
        db.rollback()

        # update custom error state (DO NOT use FAILURE manually)
        self.update_state(
            state="ERROR",
            meta={"error": str(e)}
        )

        # IMPORTANT: raise exception so Celery stores proper failure format
        raise e

    finally:
        db.close()
