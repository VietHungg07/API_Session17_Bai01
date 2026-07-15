from database import Base
from sqlalchemy import Column,Integer,String
from sqlalchemy.orm import relationship
class Warehouse_model(Base):
    __tablename__="warehouse"

    id=Column(Integer,index=True,primary_key=True)
    warehouse_name=Column(String(250),nullable=False)
    location=Column(String(250),nullable=False)

    packages=relationship("Package_model",back_populates="warehouse")