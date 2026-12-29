from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from .core.config import UPLOAD_DIR
from .api import auth, problems, submissions, progress, resumes, companies
from .db import Base, engine
from . import models

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
(UPLOAD_DIR / "avatars").mkdir(parents=True, exist_ok=True)

app=FastAPI(title='Infosys SE Preparation Portal API', version='1.0.0')
if engine.dialect.name == 'sqlite':
	Base.metadata.create_all(bind=engine)

app.add_middleware(CORSMiddleware, allow_origins=['http://localhost:5173'], allow_credentials=True, allow_methods=['*'], allow_headers=['*'])
app.mount("/api/uploads", StaticFiles(directory=str(UPLOAD_DIR)), name="uploads")
app.mount("/uploads", StaticFiles(directory=str(UPLOAD_DIR)), name="uploads_root")
app.include_router(auth.router,prefix='/api')
app.include_router(problems.router,prefix='/api')
app.include_router(submissions.router,prefix='/api')
app.include_router(progress.router,prefix='/api')
app.include_router(resumes.router,prefix='/api')
app.include_router(companies.router,prefix='/api')

@app.get('/')
def home():
    return {'message': 'PrepLab API is running'}

@app.get('/api/health')
def health(): return {'status':'ok'}

