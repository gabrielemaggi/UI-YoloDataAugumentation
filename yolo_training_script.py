import os
import csv
import json
import pandas as pd
from ultralytics import YOLO
from datetime import datetime


DATASETS = [
    {"name": "Ground Truth", "data_yaml": "dataset/Distorted/DE0/data.yaml"},
    {"name": "DE25", "data_yaml": "dataset/Distorted/DE25/data.yaml"},
    {"name": "DE50", "data_yaml": "dataset/Distorted/DE50/data.yaml"},
    {"name": "DE75", "data_yaml": "dataset/Distorted/DE75/data.yaml"},
    {"name": "DE100", "data_yaml": "dataset/Distorted/DE100/data.yaml"},


    {"name": "DM25", "data_yaml": "dataset/Distorted/DM25/data.yaml"},
    {"name": "DM50", "data_yaml": "dataset/Distorted/DM50/data.yaml"},
    {"name": "DM75", "data_yaml": "dataset/Distorted/DM75/data.yaml"},
    {"name": "DM100", "data_yaml": "dataset/Distorted/DM100/data.yaml"},

    {"name": "DH25", "data_yaml": "dataset/Distorted/DF25/data.yaml"},
    {"name": "DH50", "data_yaml": "dataset/Distorted/DF50/data.yaml"},
    {"name": "DH75", "data_yaml": "dataset/Distorted/DF75/data.yaml"},
    {"name": "DH100", "data_yaml": "dataset/Distorted/DF100/data.yaml"},
]

MODEL_NAME = "yolo11n.pt"
OUTPUT_DIR = "runs/train_brain_tumor_2"
CSV_FILE = "training_results.csv"
JSON_FILE = "training_results.json"


def train_and_evaluate(dataset):
    """Train and evaluate a model for a specific dataset."""
    model = YOLO(MODEL_NAME)
    dataset_name = dataset["name"]
    data_yaml = dataset["data_yaml"]

    print(f"Training model for {dataset_name}...")
    model.train(data=data_yaml,
                epochs=80,
                imgsz=640,
                project=OUTPUT_DIR,
                name=dataset_name,
                cache=True,
                seed=4242,
                hsv_h=0.0,
                hsv_s=0.0,
                hsv_v=0.0,
                translate=0.0,
                scale=0.0,
                fliplr=0.0,
                mosaic=0.0,
                erasing=0.0,
                auto_augment=None,  
                device=[0,1,2,3])

    print(f"Evaluating model for {dataset_name}...")
    metrics = model.val(data=data_yaml, split="test")

    results = {
        "dataset": dataset_name,
        "mAP50-95": metrics.box.map,
        "mAP50": metrics.box.map50,
        "loss": metrics.box.loss,
        "precision": metrics.box.p,
        "recall": metrics.box.r,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    return results


def log_to_json(results):
    """Salva i risultati del run in un file json, se esiste."""
    if os.path.exists(JSON_FILE):
        with open(JSON_FILE, "r") as file:
            try:
                data = json.load(file)
            except json.JSONDecodeError:
                data = []
    else:
        data = []

    data.append(results)

    with open(JSON_FILE, "w") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

def log_to_csv(results):
    """Salva i risultati del run in un file CSV, se esiste."""
    file_exists = os.path.isfile(CSV_FILE)

    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=results.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(results)


os.makedirs(OUTPUT_DIR, exist_ok=True)
for dataset in DATASETS:
    try:
        results = train_and_evaluate(dataset)
        log_to_csv(results)
        print(f"Completed {dataset['name']}")
    except Exception as e:
        print(f"Error processing {dataset['name']}: {str(e)}")


