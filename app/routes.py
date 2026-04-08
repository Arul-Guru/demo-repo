from fastapi import APIRouter
from .schemas import Products
from .database import collection
from bson import ObjectId
from fastapi import BackgroundTasks
from fastapi import WebSocket
import redis 
import requests
#in-memory 

router = APIRouter()

rds = redis.Redis()

def send_email():
    print("sending email")


# @app.websocket("/ws")
# async def websocket_message(ws: WebSocket):
#     await ws.accept()
#     while True:
#         data = await ws.receive_text()
#         await ws.send_text("hello")


# @router.get("/email")
# def send_otp(background_task: BackgroudTasks):
#     background_task.add_task(send_email)
#     #
#     #
#     return {"message":"successfuly"}


@router.post("/products")
def create_products(p: Products):
    res = collection.insert_one(p.dict())
    return {"id":str(res.inserted_id)}

@router.get("/products")
def get_all_products():
    products = []
    for p in collection.find():
        p["_id"] = str(p["_id"])
        products.append(p)

    return products

@router.get("/products/{p_id}")
def get_product(p_id: str, sort:str = "asc", price:int = None ):
    res = collection.find_one({"_id":ObjectId(p_id)}, {"_id":0})
    print(res)

    return dict(res)


