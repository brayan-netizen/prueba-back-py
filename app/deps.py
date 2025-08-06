from fastapi import Depends
from .auth import get_current_user

def get_current_active_user(current_user=Depends(get_current_user)):
    return current_user
