from fastapi import FastAPI,BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
import requests
import threading
import time
app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)
flights_data={"flights":[]}
def update_flights():
    global flights_data
    while True:
        try:
            url="https://opensky-network.org/api/states/all"
            response=requests.get(url,timeout=5)
            if response.status_code==200:
                data=response.json()
                flights_data["flights"]=data.get("states",[])
        except Exception as e:
            print("error")
        time.sleep(20);
thread=threading.Thread(target=update_flights,daemon=True)
thread.start()
@app.get("/flights")
def get_flights():
    return flights_data

