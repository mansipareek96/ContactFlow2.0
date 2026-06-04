from fastapi import FastAPI, UploadFile, File, HTTPException, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from typing import List
import pandas as pd
import os
import shutil
import io
from datetime import datetime
from processor import transform_dataframe, populate_template
from config import (
    COLUMN_MAPPING, 
    MASKED_STATIC_VALUES,
    TEMPLATE_FOLDER, 
    OUTPUT_FILENAME_PREFIX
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
        "static_values": MASKED_STATIC_VALUES
    }

@app.post("/upload")
async def upload_csvs(files: List[UploadFile] = File(...)):
    # Clear upload dir first
    for filename in os.listdir(UPLOAD_DIR):
        file_path = os.path.join(UPLOAD_DIR, filename)
        try:
            if os.path.isfile(file_path) and filename != ".gitkeep":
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
            try:
                # Use utf-8-sig to handle BOM correctly
                df = pd.read_csv(file_path, encoding='utf-8-sig')
                if not df.empty:
                    all_dfs.append(df)
            except Exception as read_err:
                print(f"Error reading file {filename}: {read_err}")
        
        if not all_dfs:
            raise HTTPException(status_code=400, detail="Uploaded CSV files are empty.")
            
        combined_df = pd.concat(all_dfs, ignore_index=True)
        
        # Transform
        final_df = transform_dataframe(combined_df)
        
        if final_df.empty:
            raise HTTPException(status_code=400, detail="No valid contact records found after processing. Please ensure your CSV files contain data.")
        
        # Find template
        template_files = [f for f in os.listdir(TEMPLATE_FOLDER) if f.endswith('.xlsx')]
        if not template_files:
            raise HTTPException(status_code=500, detail="Excel template file not found in the Templates folder.")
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

    except HTTPException as he:
        raise he
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
