# 🚀 ContactFlow2.0

**Automate your contact data transformation from CSV to professional Excel templates in seconds.**

ContactFlow2.0 is a modern, fast, and elegant web application built with FastAPI. It allows users to upload raw contact CSVs (such as Lusha exports), automatically splits phone numbers into country codes and mobile numbers, and maps all fields into a pre-defined Excel template.

---

## ✨ Features

-   **Seamless Transformation**: Maps raw CSV headers to template-specific headers automatically.
-   **Intelligent Phone Parsing**: Automatically splits phone numbers into `Country Code` and `Mobile` fields (handling international formats).
-   **Premium UI**: A clean, glassmorphic wizard interface that makes complex data processing feel simple.
-   **Privacy First**: Processing is transient. No data is stored permanently on the server; files are deleted immediately after processing.
-   **Highly Configurable**: Easily update column mappings via `config.py` without writing any code.

---

## 🛠️ Tech Stack

-   **Backend**: [FastAPI](https://fastapi.tiangolo.com/) (Python)
-   **Data Processing**: [Pandas](https://pandas.pydata.org/) & [OpenPyXL](https://openpyxl.readthedocs.io/)
-   **Frontend**: Vanilla HTML5, CSS3 (Glassmorphism), and JavaScript.
-   **Server**: Uvicorn

---

## 🚀 Getting Started

### Prerequisites

-   Python 3.9 or higher
-   pip (Python package installer)

### Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/yourusername/ContactFlow2.0_App.git
    cd ContactFlow2.0_App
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
-   **`PHONE_COLUMN`**: Specify the source phone number column.
-   **`TEMPLATE_FOLDER`**: Path to your `.xlsx` templates.

---

## 📂 Project Structure

```text
ContactFlow2.0_App/
├── frontend/          # HTML frontend files
├── static/            # Static assets (CSS/JS/Images)
├── Templates/         # Your Excel upload templates
├── uploads/           # Temporary storage for processing
├── config.py          # Column mapping & settings
├── main.py            # FastAPI application routes
├── processor.py       # Data transformation logic
├── run_app.py         # One-click startup script
└── requirements.txt   # Python dependencies
```

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## ⚠️ Important Note for Users

Keep the terminal window open while using the web app. Once you close the terminal, the local server will stop, and the web interface will no longer function.
