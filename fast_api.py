from fastapi import FastAPI,HTTPException

app=FastAPI()

items= []

@app.get("/")
def root():
    return{"hello":"team"}

@app.post("/items")
def create_item(item: str):
    items.append(item)
    return items

@app.get("/items/{item_id}")
def get_item(item_id:int)->str:
    if item_id<len(items):
        return items[item_id]
    else:
        raise HTTPException(status_code=404, detail=f"item {item_id} Not found")

@app.get("/items")
def list_item(limit : int=10):
    if limit<len(items):
        return items[0:limit]
    else:
        raise HTTPException(status_code=404,detail=f"limit Exceed")
        

