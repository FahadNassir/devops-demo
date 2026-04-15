from fastapi import FastAPI
from fastapi.responses import Response
import time
from prometheus_client import Counter, generate_latest, Histogram

# import json

# REQUEST_COUNT = Counter("request_count", "Total requests to /data")
REQUEST_COUNT = Counter(
    "data_endpoint_requests_total",
    "Total requests to /data endpoint"
)

app = FastAPI()

@app.get("/")
def root():
    return {"status": "OK"}

# @app.get("/data")
# def get_data():
#     REQUEST_COUNT.inc()
#     # log = {
#     #     "event": "data Endpoint was called",
#     #     "status": "sucess"
#     # }

#     # print(json.dumps(log))
#     return {"message": "dummy data"}

@app.get("/data")
def get_data():
    raise Exception("forced failure")

@app.get("/slow")
def slow():
    start = time.time()

    time.sleep(3)

    duration = time.time() - start
    REQUEST_LATENCY.observe(duration)

    return {"status": "slow response"}

@app.get("/test")
def test():
    return {"version": "v1"}

@app.get("/bug")
def bug():
    return {"status" : "OK", "message": "fixed"}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")

REQUEST_LATENCY = Histogram(
    "request_latency_seconds",
    "Time spent processing request"
)