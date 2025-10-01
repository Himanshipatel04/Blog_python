from passlib.context import CryptContext

pswrd_context = CryptContext(schemes=['bcrypt'],deprecated="auto")

def hash_pasword(password:str) -> str:
    return pswrd_context.hash(password)

def validate_password(plain_password, hashed_password) -> bool:
    return pswrd_context.verify(plain_password,hashed_password)