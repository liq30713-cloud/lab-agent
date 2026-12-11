from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from app.models.user import User
from app.database import Base, engine
from app.api import api
from app.common.exceptions import (
    BusinessException,
    business_exception_hadler,
    http_exception_hadler,
    validation_exception_hadler,
    global_exception_hadler,
)
from starlette.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)  # 自动帮我们创建数据库和表

app = FastAPI()
app.include_router(api)

origins = ["http://localhost:5173", "http://127.0.0.1:5173"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # 允许的前端源，不要直接写["*"]
    allow_credentials=True,  # 关键： 允许前端携带Authorization token
    allow_methods=["*"],  # 允许所有请求方法 GET POST PUT DELETE OPTIONS
    allow_headers=["*"],  # 允许所有请求头（包含Authoriza）
)

# 注册异常处理器
app.add_exception_handler(BusinessException, business_exception_hadler)
app.add_exception_handler(HTTPException, http_exception_hadler)
app.add_exception_handler(RequestValidationError, validation_exception_hadler)

# 全局的异常兜底，必须把放在最后面
app.add_exception_handler(Exception, global_exception_hadler)


@app.get("/")
def root():
    return {"FastApi工程正在运行中"}
