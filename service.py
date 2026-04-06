from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from resources import ResourceManager

import httpx
import uuid
from fastapi import WebSocket, WebSocketDisconnect
from ws_connection_manager import ws_connection_manager
from starlette.websockets import WebSocketState


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def post_lala(
    request: Request, db: Session, resources: ResourceManager, image: UploadFile
):

    # S3 Upload Operation - Platform Provisioned
    resource_id, resource_type = resources.get_resource_info(
        "resource_storage_68231147c2b3491da70a1747e57844d9"
    )
    api_base_path = resources.get_api_base_path(resource_type)

    # Stream file without loading into memory
    await image.seek(0)  # Reset file pointer
    async with httpx.AsyncClient() as client:
        upload_params = {}
        upload_params["object_key"] = image.filename

        upload_response = await client.post(
            f"{resources.platform_base_url}{api_base_path}/{resource_id}/files",
            headers=await resources.get_platform_auth_headers(),
            files={
                "file": (
                    upload_params.get("object_key", image.filename),
                    image.file,
                    image.content_type,
                )
            },
            params=upload_params,
        )
        response_data = upload_response.json()
    alla = response_data.get("value", response_data)

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"alalala": alla},
    }
    return res


async def websocket_ws_test(websocket: WebSocket):
    client_id = str(uuid.uuid4())

    await ws_connection_manager.connect(websocket, client_id)
    try:
        # on_connect

        joiningmsg = "someone joined :" + " " + client_id

        await ws_connection_manager.broadcast(joiningmsg, send_method="send_text")
        # on_message
        while True:

            msgreturn = await ws_connection_manager.receive_text(client_id)

            msgrecievews = (
                "this is the message" + " " + msgreturn + " " + "by" + " " + client_id
            )

            await websocket.send_text("got your mesage brooo")

            await ws_connection_manager.broadcast(msgrecievews, send_method="send_text")
    except WebSocketDisconnect:
        pass
    finally:
        ws_connection_manager.disconnect(client_id)

    res = {}
    return res
