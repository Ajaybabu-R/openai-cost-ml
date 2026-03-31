from fastapi import FastAPI, UploadFile, File
import pandas as pd
import json
import tempfile

from src.ingestion.load_data import load_data
from src.processing.clean_data import clean_cost_data, aggregate_cost
from src.anomaly.detect_anomaly import detect_anomalies
from src.llm.context_builder import build_context
from src.llm.generate_insights import get_llm_client, generate_insight

app = FastAPI()

# Initialize LLM once
client = get_llm_client()


@app.get("/")
def home():
    return {"message": "Cloud Cost Optimization API is running 🚀"}


@app.post("/analyze-cost")
async def analyze_cost(file: UploadFile = File(...)):
    try:
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp.write(await file.read())
            file_path = tmp.name

        # Pipeline
        df = load_data(file_path)
        df_clean = clean_cost_data(df)
        df_final = aggregate_cost(df_clean)
        df_anomaly = detect_anomalies(df_final)

        contexts = build_context(df_anomaly)

        results = []

        for ctx in contexts:
            insight = generate_insight(client, ctx)
            results.append(insight)

        return {
            "status": "success",
            "anomalies_detected": len(results),
            "insights": results
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }