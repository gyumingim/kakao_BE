#!/bin/bash

# 데이터베이스 테이블 생성
python -c "
from database.database import engine, Base
print('Creating database tables...')
Base.metadata.create_all(bind=engine)
print('Database tables created successfully!')
"

# 서버 시작
uvicorn main:app --host 0.0.0.0 --port $PORT
