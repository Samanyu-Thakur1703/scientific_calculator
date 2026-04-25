# Scientific Calculator

A Streamlit-based scientific calculator with history, advanced functions, and a light UI.

## Requirements

- Python 3.8+
- `streamlit` (specified in `requirements.txt`)

## Setup

1. Create and activate a Python virtual environment.
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
2. Install dependencies.
   ```bash
   pip install -r requirements.txt
   ```

## Run

```bash
streamlit run app.py
```

Then open the local URL shown by Streamlit in your browser.

## Files

- `app.py` - main Streamlit application
- `calculator.py` - evaluation logic and helper functions
- `styles.py` - injected CSS for styling
- `requirements.txt` - Python dependency list
- `test_calculator.py` - calculator tests
- `test_script.py` - additional test or script file
