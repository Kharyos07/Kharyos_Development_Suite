from fastapi import FastAPI, Query
from app.recorder import record_rtsp
import os
from uuid import uuid4

app = FastAPI()

@app.get("/record")
def record(rtsp_url: str = Query(...), duration: int = Query(10)):
    filename = f"recording_{uuid4().hex}.mp4"
    output_path = os.path.join("/output", filename)
    
    try:
        record_rtsp(rtsp_url, output_path, duration)
        return {"message": "Recording complete", "file": filename}
    except Exception as e:
        return {"error": str(e)}
