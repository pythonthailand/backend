from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.member import Member, ThemeEnum
from app.schemas.member import MemberRegister, MemberLogin, MemberResponse, TokenResponse, ThemeUpdate
from app.auth.jwt import create_access_token, get_current_member
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
def register(data: MemberRegister, db: Session = Depends(get_db)):
    if db.query(Member).filter(Member.email == data.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    if db.query(Member).filter(Member.username == data.username).first():
        raise HTTPException(status_code=400, detail="Username already taken")

    member = Member(
        email=data.email,
        username=data.username,
        hashed_password=pwd_context.hash(data.password),
        full_name=data.full_name,
        phone=data.phone,
    )
    db.add(member)
    db.commit()
    db.refresh(member)

    token = create_access_token(data={"sub": member.id})
    return TokenResponse(access_token=token, member=member)


@router.post("/login", response_model=TokenResponse)
def login(data: MemberLogin, db: Session = Depends(get_db)):
    member = db.query(Member).filter(Member.username == data.username).first()
    if not member or not pwd_context.verify(data.password, member.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token(data={"sub": member.id})
    return TokenResponse(access_token=token, member=member)


@router.get("/me", response_model=MemberResponse)
def get_me(member: Member = Depends(get_current_member)):
    return member


@router.get("/theme", response_model=ThemeUpdate)
def get_theme(member: Member = Depends(get_current_member)):
    val = member.theme_preference.value if hasattr(member.theme_preference, 'value') else member.theme_preference
    return {"theme": val}


@router.put("/theme", response_model=ThemeUpdate)
def update_theme(data: ThemeUpdate, db: Session = Depends(get_db), member: Member = Depends(get_current_member)):
    member.theme_preference = data.theme
    db.commit()
    db.refresh(member)
    val = member.theme_preference.value if hasattr(member.theme_preference, 'value') else member.theme_preference
    return {"theme": val}
