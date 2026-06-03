import os
import pandas as pd
import openpyxl
import re
from config import (
    TEMPLATE_FOLDER, 
    COLUMN_MAPPING, 
    PHONE_COLUMN,
    COUNTRY_CODE_HEADER,
    MOBILE_HEADER
)

# ==========================================
# TRANSFORMATION LOGIC
# ==========================================

def split_phone_number(phone_str):
    """
    Splits a phone number string into Country Code and Mobile.
    Assumes Mobile is the last 10 digits if the total digits > 10.
    Returns (country_code, mobile)
    """
    if not phone_str or pd.isna(phone_str):
        return "", ""
    
    # Remove all non-numeric characters
    numeric_only = re.sub(r'\D', '', str(phone_str))
    
    if not numeric_only:
        return "", ""
    
    if len(numeric_only) <= 10:
        return "", numeric_only
    else:
        # Last 10 digits as mobile, everything before as country code
        mobile = numeric_only[-10:]
        country_code = numeric_only[:-10]
        return country_code, mobile

def transform_dataframe(combined_df, mapping=COLUMN_MAPPING):
    """
    Transforms a combined dataframe based on mappings and phone logic.
    """
    transformed_rows = []
    for _, row in combined_df.iterrows():
        new_row = {}
        
        # Standard mappings
        for csv_col, template_col in mapping.items():
            if csv_col in combined_df.columns:
                new_row[template_col] = row[csv_col]
        
        # Phone transformation
        if PHONE_COLUMN in combined_df.columns:
            cc, mobile = split_phone_number(row[PHONE_COLUMN])
            new_row[COUNTRY_CODE_HEADER] = cc
            new_row[MOBILE_HEADER] = mobile
            
        transformed_rows.append(new_row)
    
    return pd.DataFrame(transformed_rows)

def populate_template(template_path, final_df):
    """
    Loads the template and populates it with the transformed data.
    Returns the workbook object.
    """
    # We use openpyxl to keep the structure and Sheet 2
    wb = openpyxl.load_workbook(template_path)
    sheet1 = wb.worksheets[0] # Sheet 1 (usually first)
    
    # Get headers from Sheet 1 to map correctly
    headers = [cell.value for cell in sheet1[1]]
    
    # Clear existing data in Sheet 1 (from row 2 onwards)
    for row in sheet1.iter_rows(min_row=2):
        for cell in row:
            cell.value = None
    
    # Fill in the new data
    for i, row_data in final_df.iterrows():
        for col_name, value in row_data.items():
            if col_name in headers:
                col_index = headers.index(col_name) + 1
                # Ensure numeric strings don't become scientific notation in Excel
                cell = sheet1.cell(row=i+2, column=col_index, value=value)
                if col_name in [MOBILE_HEADER, COUNTRY_CODE_HEADER] and value:
                    cell.number_format = '@' # Text format
    return wb
