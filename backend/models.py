from sqlalchemy import Column, Integer, String, DateTime
from .database import Base
from datetime import datetime

class Image(Base):
    __tablename__ = "images"

    id = Column(Integer, primary_key=True, index=True)
    file_name = Column(String(255), unique=True, index=True)
    file_url = Column(String(512))
    upload_time = Column(DateTime, default=datetime.utcnow)
