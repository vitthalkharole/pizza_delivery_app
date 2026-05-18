from fastapi import APIRouter,status
from database import Session ,engine
from schemas import SignUpModel
from models import User
from fastapi.exceptions import HTTPException
from pwdlib import PasswordHash

password_hash =PasswordHash.recommended()#object creation of passwordhash

def get_password_hash(password):# method return password in hash from
    return password_hash.hash(password)


auth_router = APIRouter(
    prefix='/auth',
    tags=['auth']
    )


session = Session(bind=engine)



@auth_router.post('/signup',response_model=SignUpModel,status_code=status.HTTP_201_CREATED)
async def signup(user:SignUpModel):
    db_email=session.query(User).filter(User.email==user.email).first()# it return None ok not return none database madhye he email ahe ka nahi tar ok

    if db_email is not None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
        detail="Email Already Exist")
    

    db_username=session.query(User).filter(User.username==user.username).first()# it return None ok not database madhye he email ahe ka nahi tar ok

    if db_username is not None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
        detail="Username Already Exist")
    

    hash_password =get_password_hash(user.password)
    

    new_user=User(
        username=user.username,
        email =user.email,
        password=hash_password,
        is_active=user.is_active,
        is_staff=user.is_staff

    )

    session.add(new_user)

    session.commit()

    return new_user



    
    
