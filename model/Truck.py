from database import Base
from sqlalchemy import Column,Integer,String
from sqlalchemy.orm import relationship
from .Package import package_truck
class Truck_model(Base):
    __tablename__="truck"

    id=Column(Integer,index=True,primary_key=True)
    license_plate=Column(String(250),nullable=False)

    packages = relationship("Package_model", secondary=package_truck, back_populates="trucks")