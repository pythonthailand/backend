# Backend API

REST API สำหรับจัดการสินค้า, Blog, สมาชิก, ตะกร้าสินค้า และคำสั่งซื้อ

## Tech Stack

- **Framework:** FastAPI
- **Database:** SQLite + SQLAlchemy ORM
- **Auth:** JWT (python-jose) + bcrypt

## Getting Started

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API docs: http://localhost:8000/docs

## API Endpoints

### Authentication
| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/auth/register` | สมัครสมาชิก |
| POST | `/api/auth/login` | เข้าสู่ระบบ |
| GET | `/api/auth/me` | ดูข้อมูลของตัวเอง |
| GET | `/api/auth/theme` | ดูค่า theme (light/dark) |
| PUT | `/api/auth/theme` | อัปเดตค่า theme |

### Products, Blogs, Cart & Orders
| Method | Path | Description |
|--------|------|-------------|
| CRUD | `/api/products/` | จัดการสินค้า |
| CRUD | `/api/blogs/` | จัดการบทความ |
| CRUD | `/api/cart/items` | จัดการตะกร้าสินค้า |
| POST | `/api/cart/checkout` | สั่งซื้อสินค้า |
| GET | `/api/cart/orders` | ดูประวัติคำสั่งซื้อ |
