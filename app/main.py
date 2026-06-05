from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import products, blogs, members, carts

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Backend API",
    description="REST API สำหรับจัดการสินค้า, Blog, สมาชิก, ตะกร้าสินค้า และคำสั่งซื้อ",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(products.router, prefix="/api")
app.include_router(blogs.router, prefix="/api")
app.include_router(members.router, prefix="/api")
app.include_router(carts.router, prefix="/api")


@app.get("/")
def root():
    return {"message": "Backend API is running", "docs": "/docs"}
