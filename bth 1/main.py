from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db, Base, engine
from schemas import *
import service

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.post("/warehouses",status_code=201)
def create(data: WarehouseCreate,db: Session = Depends(get_db)):
    return service.create_warehouse(db,data)


@app.get("/warehouses/{warehouse_id}",response_model=WarehouseDetailResponse)
def detail(warehouse_id:int,db:Session = Depends(get_db)):
    warehouse = service.get_warehouse_detail(db,warehouse_id)
    if not warehouse:
        raise HTTPException(status_code=404,detail="Warehouse not found")

    return warehouse

@app.patch("/packages/{package_id}")
def update(package_id:int,data:PackageUpdate,db:Session=Depends(get_db)):
    package = service.update_package(db,package_id,data)
    if not package:
        raise HTTPException(status_code=404,detail="Package not found")

    return package


@app.delete("/waybills/{waybill_id}")
def delete(waybill_id:int,db:Session=Depends(get_db)):
    result = service.delete_waybill(db,waybill_id)
    if not result:
        raise HTTPException(
            status_code=404, detail="Waybill not found")

    return {
        "message":"Delete successfully"
    }