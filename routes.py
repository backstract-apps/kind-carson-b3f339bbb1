from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
from resources import ResourceManager

from middleware.application_middleware import default_dependency
from fastapi import WebSocket
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Global resource manager instance
resource_manager = ResourceManager()

def get_resource_manager():
    return resource_manager

@router.post('/lala')
async def post_lala(request: Request, image: UploadFile, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_lala(request, db, resources, image)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.websocket('/ws/test')
async def websocket_ws_test_handler(websocket: WebSocket):
    await service.websocket_ws_test(websocket)

