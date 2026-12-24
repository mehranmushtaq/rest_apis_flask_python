from flask import Flask,request
app = Flask(__name__)

stores =[
    {
        "name":"My Store",
        "items":[
            {
            "name":"chair",
            "price":15.99
            }
        ]
    }
]
@app.get("/stores") #end point http://127.0.0.1:5000/stores
def get_stores():
    return{"stores":stores}

@app.post("/stores")
def create_store():
    request_data = request.get_json()
    new_store ={"name":request_data["name"],"items":[]}
    stores.append(new_store)
    return new_store,201

@app.post("/stores/<string:name>/item")
def create_item(name):
    request_data = request.get_json()
    for store in stores:
        if store["name"]==name:
            new_item ={"name":request_data["name"],"price":request_data["price"]}
            store["items"].append(new_item)
            return new_item,201
    return{"message":"store not found"},404

@app.post("/stores/<string:name>")
def get_store(name):
    for store in stores:
        if store["name"]==name:
            return store
    return{"message":"store not found"},404

@app.post("/stores/<string:name>/item")
def get_item(name):
    for store in stores:
        if store["name"]==name:
            return {"items":store["items"]}
    return{"message":"store not found"},404
