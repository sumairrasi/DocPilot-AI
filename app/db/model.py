from sqlalchemy import Column, Integer, String, ForeignKey,JSON,UniqueConstraint
from sqlalchemy.orm import relationship
from app.db.base import Base


class ValidateModel(Base):
    __tablename__ = "validate"

    id = Column(Integer, primary_key=True, index=True)
    field_id = Column(String, nullable=False, index=True)
    doc_type = Column(String, nullable=False)
    doc_name= Column(String,nullable=False)
    

    enquiry_id=Column(String,nullable=False)
    description=Column(String,nullable=False)
    validation_status = Column(String, nullable=False)
    status = Column(String, nullable=False)

    extracts=relationship("ExtractedModel",back_populates="validation")


class ExtractedModel(Base):
    __tablename__ = "extract"
   

    id = Column(Integer, primary_key=True, index=True)
    validation_id= Column(ForeignKey("validate.id"),nullable=False)
    doc_metadata=Column(JSON,nullable=False)

    validation=relationship("ValidateModel",back_populates="extracts")
