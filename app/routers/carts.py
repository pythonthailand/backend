from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.cart import CartItem, Order, OrderItem
from app.models.product import Product
from app.schemas.cart import CartItemCreate, CartItemUpdate, CartItemResponse, OrderCreate, OrderResponse
from app.auth.jwt import get_current_member

router = APIRouter(prefix="/cart", tags=["Cart & Orders"])


@router.get("/items", response_model=List[CartItemResponse])
def list_cart_items(db: Session = Depends(get_db), member=Depends(get_current_member)):
    return db.query(CartItem).filter(CartItem.member_id == member.id).all()


@router.post("/items", response_model=CartItemResponse, status_code=status.HTTP_201_CREATED)
def add_to_cart(data: CartItemCreate, db: Session = Depends(get_db), member=Depends(get_current_member)):
    product = db.query(Product).filter(Product.id == data.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    existing = db.query(CartItem).filter(
        CartItem.member_id == member.id,
        CartItem.product_id == data.product_id,
    ).first()
    if existing:
        existing.quantity += data.quantity
        db.commit()
        db.refresh(existing)
        return existing

    item = CartItem(member_id=member.id, product_id=data.product_id, quantity=data.quantity)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.put("/items/{item_id}", response_model=CartItemResponse)
def update_cart_item(item_id: int, data: CartItemUpdate, db: Session = Depends(get_db), member=Depends(get_current_member)):
    item = db.query(CartItem).filter(CartItem.id == item_id, CartItem.member_id == member.id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    item.quantity = data.quantity
    db.commit()
    db.refresh(item)
    return item


@router.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_cart_item(item_id: int, db: Session = Depends(get_db), member=Depends(get_current_member)):
    item = db.query(CartItem).filter(CartItem.id == item_id, CartItem.member_id == member.id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    db.delete(item)
    db.commit()


@router.post("/checkout", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
def checkout(data: OrderCreate, db: Session = Depends(get_db), member=Depends(get_current_member)):
    cart_items = db.query(CartItem).filter(CartItem.member_id == member.id).all()
    if not cart_items:
        raise HTTPException(status_code=400, detail="Cart is empty")

    total = 0.0
    order_items = []
    for cart_item in cart_items:
        product = db.query(Product).filter(Product.id == cart_item.product_id).first()
        if not product:
            continue
        if product.stock < cart_item.quantity:
            raise HTTPException(status_code=400, detail=f"Insufficient stock for {product.name}")
        total += product.price * cart_item.quantity
        order_items.append(OrderItem(
            product_id=product.id,
            product_name=product.name,
            price=product.price,
            quantity=cart_item.quantity,
        ))
        product.stock -= cart_item.quantity

    order = Order(
        member_id=member.id,
        total_amount=total,
        shipping_address=data.shipping_address,
        items=order_items,
    )
    db.add(order)
    for item in cart_items:
        db.delete(item)
    db.commit()
    db.refresh(order)
    return order


@router.get("/orders", response_model=List[OrderResponse])
def list_orders(db: Session = Depends(get_db), member=Depends(get_current_member)):
    return db.query(Order).filter(Order.member_id == member.id).all()


@router.get("/orders/{order_id}", response_model=OrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db), member=Depends(get_current_member)):
    order = db.query(Order).filter(Order.id == order_id, Order.member_id == member.id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order
