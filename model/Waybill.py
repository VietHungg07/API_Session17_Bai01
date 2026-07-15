from database import Base
from sqlalchemy import Column,Integer,String,ForeignKey
from sqlalchemy.orm import relationship
class Waybill_model(Base):
    __tablename__="waybill"

    id=Column(Integer,index=True,primary_key=True)
    tracking_number=Column(String(250),nullable=False)
    shipping_status=Column(String(250),nullable=False)
    
    package_id=Column(Integer,ForeignKey("package.id"),unique=True)
    package=relationship("Package_model",back_populates="waybill")