import uvicorn
import webbrowser
import threading
import time
import os
import sys

# Change directory to the script's location
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def open_browser():
    """Wait for server to start then open browser"""
    time.sleep(1.5)
    print("\n🚀 Opening ContactFlow2.0 in your browser...")
    webbrowser.open("http://localhost:8000")

if __name__ == "__main__":
    print("="*40)
    print("✨ ContactFlow2.0 App Starting...")
    print("="*40)
    
    # Start browser in a separate thread
    threading.Thread(target=open_browser, daemon=True).start()
    
    # Run the server
    from main import app
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")
