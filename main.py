from fastapi import FastAPI, UploadFile, File, HTTPException, Request
from fastapi.responses import HTMLResponse, FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from typing import List
import pandas as pd
import os
import shutil
import io
from datetime import datetime
from processor import transform_dataframe, populate_template
from config import (
    COLUMN_MAPPING, 
    TEMPLATE_FOLDER, 
    OUTPUT_FILENAME_PREFIX,
    PHONE_COLUMN,
    COUNTRY_CODE_HEADER,
    MOBILE_HEADER
)

app = FastAPI()

# Setup folders
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Mount static files (for CSS/JS)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def get_index():
    with open("frontend/index.html", "r") as f:
        return f.read()

@app.get("/config")
async def get_config():
    return {
        "mapping": COLUMN_MAPPING,
        "phone_column": PHONE_COLUMN,
        "country_code_header": COUNTRY_CODE_HEADER,
        "mobile_header": MOBILE_HEADER
    }

@app.post("/upload")
async def upload_csvs(files: List[UploadFile] = File(...)):
    # Clear upload dir first
    for filename in os.listdir(UPLOAD_DIR):
        file_path = os.path.join(UPLOAD_DIR, filename)
        try:
            if os.path.isfile(file_path):
                os.unlink(file_path)
        except Exception as e:
            print(f"Failed to delete {file_path}. Reason: {e}")

    saved_files = []
    for file in files:
        if not file.filename.endswith('.csv'):
            continue
        file_path = os.path.join(UPLOAD_DIR, file.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        saved_files.append(file.filename)
    
    if not saved_files:
        raise HTTPException(status_code=400, detail="No valid CSV files uploaded.")
    
    return {"message": f"Successfully uploaded {len(saved_files)} files.", "files": saved_files}

@app.post("/process")
async def process_data():
    csv_files = [f for f in os.listdir(UPLOAD_DIR) if f.endswith('.csv')]
    if not csv_files:
        raise HTTPException(status_code=400, detail="No files found to process.")

    try:
        # Read all CSVs
        all_dfs = []
        for filename in csv_files:
            file_path = os.path.join(UPLOAD_DIR, filename)
            df = pd.read_csv(file_path, encoding='utf-8-sig')
            all_dfs.append(df)
        
        combined_df = pd.concat(all_dfs, ignore_index=True)
        
        # Transform
        final_df = transform_dataframe(combined_df)
        
        # Find template
        template_files = [f for f in os.listdir(TEMPLATE_FOLDER) if f.endswith('.xlsx')]
        if not template_files:
            raise HTTPException(status_code=500, detail="Template file not found.")
        template_path = os.path.join(TEMPLATE_FOLDER, template_files[0])
        
        # Populate
        wb = populate_template(template_path, final_df)
        
        # Save to buffer
        buffer = io.BytesIO()
        wb.save(buffer)
        buffer.seek(0)
        
        # Prepare filename
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        output_filename = f"{OUTPUT_FILENAME_PREFIX}_{timestamp}.xlsx"
        
        # Clean up uploads immediately
        for filename in csv_files:
            os.remove(os.path.join(UPLOAD_DIR, filename))

        return StreamingResponse(
            buffer, 
            media_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            headers={"Content-Disposition": f"attachment; filename={output_filename}"}
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
