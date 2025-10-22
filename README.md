# Google Auth Demo

## Installation

### 1. Create and activate a virtual environment
```bash
# macOS / Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment variables
Create a `.env` file in the root directory:

```env
GOOGLE_CLIENT_ID=
GOOGLE_CLIENT_SECRET=
GOOGLE_REDIRECT_URI=
MONGO_URI=mongodb:
JWT_SECRET=supersecret
```

---

## 4.Run the Server

Start the FastAPI development server:

```bash
uvicorn main:app --reload
```

You should see something like:

```
INFO:     Uvicorn running on http://127.0.0.1:8000
```
