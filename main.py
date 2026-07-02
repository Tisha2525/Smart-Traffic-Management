from fastapi import FastAPI, UploadFile, File
from detector import annotate_image
from traffic_logic import calculate_signal
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse 
from database import (
    get_connection,
    save_prediction,
    get_all_predictions
)

from database import (
    get_connection,
    save_prediction,
    get_all_predictions,
    get_statistics
)
import shutil
import os

app = FastAPI(
    title="Smart Traffic Management System",
    version="1.0"
)

app = FastAPI(
    title="Smart Traffic Management System",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_FOLDER = "../uploads"
OUTPUT_FOLDER = "../output"


@app.get("/")
def home():
    return {
        "Project": "AI Based Smart Traffic Management System",
        "Status": "Backend Running"
    }


@app.get("/test-db")
def test_db():
    try:
        conn = get_connection()
        conn.close()

        return {
            "status": "success",
            "message": "Database Connected Successfully"
        }

    except Exception as e:
        return {
            "status": "failed",
            "message": str(e)
        }


@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    # Create folders if they don't exist
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    # Save uploaded image
    image_path = os.path.join(UPLOAD_FOLDER, file.filename)
    output_path = os.path.join(OUTPUT_FOLDER, "result.jpg")

    with open(image_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Detect vehicles lane-wise and annotate image
    lane_counts = annotate_image(image_path, output_path)

    result = {}

    # Calculate signal timing for each lane
    for lane, count in lane_counts.items():

        level, signal = calculate_signal(count)

        result[lane] = {
            "vehicles": count,
            "traffic_level": level,
            "signal_time": signal
        }

    # Extract signal values
    lane1_signal = result["Lane 1"]["signal_time"]
    lane2_signal = result["Lane 2"]["signal_time"]
    lane3_signal = result["Lane 3"]["signal_time"]
    lane4_signal = result["Lane 4"]["signal_time"]

    # Calculate total vehicles
    total_vehicles = sum(lane_counts.values())

    # Save prediction in MySQL
    save_prediction(
        file.filename,

        lane_counts["Lane 1"],
        lane_counts["Lane 2"],
        lane_counts["Lane 3"],
        lane_counts["Lane 4"],

        lane1_signal,
        lane2_signal,
        lane3_signal,
        lane4_signal,

        total_vehicles
    )

    # Return API response
    return {
        "message": "Prediction Successful",
        "lanes": result,
        "total_vehicles": total_vehicles,
        "output_image": output_path
    }


@app.get("/history")
def history():

    data = get_all_predictions()

    return {
        "total_records": len(data),
        "history": data
    }

@app.get("/statistics")
def statistics():

    stats = get_statistics()

    return stats

@app.get("/download-image")
def download_image():

    image_path = "../output/result.jpg"

    if os.path.exists(image_path):
        return FileResponse(
            path=image_path,
            media_type="image/jpeg",
            filename="traffic_result.jpg"
        )

    return {
        "status": "failed",
        "message": "No processed image found."
    }