from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.analyzer import analyze_file
import tempfile
import shutil
from app.lib.gemini_service import analyze_metrics

app = FastAPI(title="Log Analyzer")

# Middlewaeres for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# upload route and analysis
@app.post("/upload")
async def upload_log_file(
    file: UploadFile = File(...)
):
    if not file.filename.endswith(".txt"):
        raise HTTPException(status_code=400, detail="Only .txt file log allowed.")
    
    # Save uploaded file to a temporary location
    with tempfile.NamedTemporaryFile(delete=False, suffix=".txt") as tmp:
        shutil.copyfileobj(file.file, tmp)
        temp_path = tmp.name

    metrics = analyze_file(temp_path)

    ai_analysis = analyze_metrics(metrics)

    return {
        "fileName": file.filename,
        "metrics" : metrics,
        "ai_analysis": ai_analysis 
    }

