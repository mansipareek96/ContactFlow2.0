# ==========================================
# TOOL CONFIGURATION (Edit this file if needed)
# ==========================================

# 1. Folder Names
TEMPLATE_FOLDER = "Templates"
UPLOAD_DIR = "uploads"

# 2. Dynamic CSV to Template Column Mappings
# Maps CSV fields to Template fields
COLUMN_MAPPING = {
    "First Name + Last Name": ["Lead Name", "Contact Name"],
    "Company Name": "Lead Company",
    "Job Title": "Designation",
    "Work Email": "Email",
    "Phone 1": "Mobile Number"
}

# 3. Static/Constant Values to set for each row
STATIC_VALUES = {
    "Location": "India",
    "Industry": "Others",
    "FunctionArea": "Others",
    "Status": "Lead Created",
    "Lead Manager Email": "mansi.pareek@antal.com",
    "Comments": "-"
}

# For UI masking
MASKED_STATIC_VALUES = {
    "Location": "India",
    "Industry": "Others",
    "FunctionArea": "Others",
    "Status": "Lead Created",
    "Lead Manager Email": "mXXX@XXX",
    "Comments": "-"
}

# 4. Output Settings
OUTPUT_FILENAME_PREFIX = "Processed_Contacts"
