## Build ShopBot with Tool Calling


## Step 1: Set up and run the app
1. Create and activate a virtual environment, then install the packages:

   **Windows (PowerShell)**
   ```powershell
   cd backend
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```

   **macOS / Linux**
   ```bash
   cd backend
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

   Your prompt now starts with **`(.venv)`**. If PowerShell says *"running scripts is disabled"*, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate again.

3. Copy the settings template: `Copy-Item .env.example .env` (Windows) or `cp .env.example .env` (macOS/Linux).

4. Open `backend/.env`, paste your key, and **save**:
   ```ini
   GROQ_API_KEY=gsk_your_real_key_goes_here
   ```

5. Check your setup:
   ```bash
   python check.py setup
   ```
   You should see `6 passed, 0 failed`.

6. Start the server, and leave this terminal running:
   ```bash
   python -m uvicorn app.main:app --reload
   ```

7. Open **<http://localhost:8000>**.

8. Open **<http://localhost:8000/health>** and confirm `"api_key_configured": true`. The key itself never reaches the browser.

9. Open a **second terminal** (the **+** button in the terminal panel) for running checks. Run `cd backend` and activate the venv again.

✅ **Checkpoint:** the chat page loads and `check.py setup` passes.

---


