## Smart Social App

# Backend (install)

1) open cmd navigate to repository
2) cd backend
3) python -m venv .venv (create virtual environment)
4) .venv\Scripts\activate.bat
5) pip install -r requirements.txt
6) open backend/.env and rename PROJECT_ROOT
7) save your google-vision-api.json key in backend/

# Backend (run)

1) open cmd navigate to repository
2) cd backend
3) .venv\Scripts\activate.bat
4) python main.py

# Frontend (install)

1) install nodejs
1) cd frontend
2) npm install

# Frontend (run)

1) cd frontend
2) npm start
3) http://localhost:4201/ 


# [OPTIONAL] DEPLOYMENT: Run Backend on PC & frontend on Vercel 

1) (cmd) C:\git\adnavem\flask_n_angular_1\backend> python3 main.py
1) (cmd) ngrok http 5000
2) update "https://59a983db5fd4.ngrok-free.app" to api.service.ts -> API_URL
3) (cmd) C:\git\adnavem\flask_n_angular_1\frontend>ng build --configuration production
4) (cmd) C:\git\adnavem\flask_n_angular_1\frontend>vercel --prod 
5) view link on internet