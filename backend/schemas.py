from pydantic import BaseModel
from datetime import datetime

class ImageBase(BaseModel):
    file_name: str
    file_url: str

class ImageCreate(ImageBase):
    pass

class ImageOut(ImageBase):
    id: int
    upload_time: datetime

    class Config:
        orm_mode = True
