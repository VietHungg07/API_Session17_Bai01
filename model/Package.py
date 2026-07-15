from database import Base
from sqlalchemy import Column,Integer,String,Float,ForeignKey,Table
from sqlalchemy.orm import relationship

package_truck = Table(
    "package_truck",
    Base.metadata,
    Column("package_id", Integer, ForeignKey("package.id"), primary_key=True),
    Column("truck_id", Integer, ForeignKey("truck.id"), primary_key=True)
)
class Package_model(Base):
    __tablename__="package"

    id=Column(Integer,index=True,primary_key=True)
    package_code=Column(String(250),nullable=False,unique=True)
    weight=Column(Float,nullable=False)

    warehouse_id=Column(Integer,ForeignKey("warehouse.id"))
    warehouse=relationship("Warehouse_model",back_populates="packages")

    waybill=relationship("Waybill_model",back_populates="package",uselist=False)

    trucks = relationship("Truck_model", secondary=package_truck, back_populates="packages")