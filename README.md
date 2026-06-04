# 🚀 ContactFlow 2.0

**Automate your contact data transformation from raw CSV exports to professional Excel templates in seconds.**

ContactFlow 2.0 is a modern, fast, and elegant web application built with FastAPI. It allows users to upload contact CSVs, automatically formats phone numbers, combines names, and maps all fields into a pre-defined Excel template.

---

## ✨ Features

-   **Seamless Transformation**: Maps raw CSV fields to template-specific headers automatically.
-   **Intelligent Phone Formatting**: Automatically parses phone numbers, stripping country prefixes to retain standard 10-digit mobile numbers.
-   **Name Merging**: Combines First Name and Last Name fields into single Lead/Contact Name entries.
-   **Premium UI**: A clean, glassmorphic wizard interface that makes data processing feel simple.
-   **Privacy First**: Processing is transient. No data is stored permanently on the server; files are deleted immediately after processing.
-   **Configurable Settings**: Easily customize dynamic mappings and fixed defaults via `config.py`.

---

## 🛠️ Tech Stack

-   **Backend**: [FastAPI](https://fastapi.tiangolo.com/) (Python)
-   **Data Processing**: [Pandas](https://pandas.pydata.org/) & [OpenPyXL](https://openpyxl.readthedocs.io/)
-   **Frontend**: Vanilla HTML5, CSS3 (Glassmorphic design), and JavaScript.
-   **Server**: Uvicorn

---

## 🚀 Getting Started

### Prerequisites

-   Python 3.9 or higher
-   pip (Python package installer)

### Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/yourusername/ContactFlow.git
    cd ContactFlow
    ```

2.  **Create a virtual environment**:
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate  # On Windows use `.venv\Scripts\activate`
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

### Running the App

Simply run the startup script:
```bash
python3 run_app.py
```
The app will automatically open in your default browser at `http://localhost:8000`.

---

## ⚙️ Configuration

You can customize the tool's behavior by editing `config.py`:

-   **`COLUMN_MAPPING`**: Define which CSV columns map to which Excel headers.
-   **`STATIC_VALUES`**: Specify fixed values (e.g., Location, Status, Lead Manager Email) to apply to all processed rows.
-   **`TEMPLATE_FOLDER`**: Path to your `.xlsx` templates folder.

---

## 📂 Project Structure

```text
ContactFlow/
├── frontend/          # HTML frontend files
├── static/            # Static assets (CSS/JS)
├── Templates/         # Target Excel templates
├── uploads/           # Temporary storage for processing
├── config.py          # Column mapping & settings
├── main.py            # FastAPI application routes
├── processor.py       # Data transformation logic
├── run_app.py         # One-click startup script
└── requirements.txt   # Python dependencies
```

---

## 📄 License

This project is licensed under the MIT License.
