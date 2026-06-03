# ==========================================
# TOOL CONFIGURATION (Edit this file if needed)
# ==========================================

# 1. Folder Names
# These folders are used to store your templates and temporary data.
TEMPLATE_FOLDER = "Templates"
UPLOAD_DIR = "uploads"

# 2. Column Mapping
# This tells the script which CSV column goes to which Excel column.
# Format: "CSV Header Name": "Excel Header Name"
COLUMN_MAPPING = {
    "First Name": "Firstname",
    "Last Name": "Lastname",
    "Work Email": "Email",
    "Company Name": "Current Company"
}

# 3. Phone Transformation Settings
# Which CSV column has the phone number?
PHONE_COLUMN = "Phone 1"
# What should the Excel headers be for the split parts?
COUNTRY_CODE_HEADER = "Country Code"
MOBILE_HEADER = "Mobile"

# 3. Output Settings
# The prefix for the generated Excel file.
OUTPUT_FILENAME_PREFIX = "Processed_Contacts"
