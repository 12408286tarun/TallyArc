COMMERCE AI — React edition
Windows: install Python and Node.js LTS, extract entire ZIP, double click RUN-DASHBOARD.bat.
Alternatively open two terminals at project root:
  python -m pip install -r backend/requirements.txt
  python -m uvicorn backend.main:app --port 8000
Second terminal:
  cd frontend
  npm install
  npm run dev
Open http://127.0.0.1:5173. Keep both terminals running.
Original project files are retained, including the old Streamlit dashboard.
React uses saved historical regression test predictions; it does not run fresh model inference. Live mode replays historical records, not real-time orders. Chart backgrounds use translucent vector illustrations.
Python API tested locally. React build/browser verification not completed because npm registry unavailable in authoring environment.

FINAL THEME: Emerald #0F5C45, white #FFFFFF, tangerine #F28C28. Six local WebP graph assets included. Historical playback is not live sales.
