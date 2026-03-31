from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from websocket_manager import ConnectionManager
from chat_service import add_message
from storage import save_message, load_messages

app = FastAPI()
manager = ConnectionManager()

# Load old messages at startup
chat_history = load_messages()

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)

    # Send old messages to new user
    for msg in chat_history:
        await websocket.send_text(msg)

    try:
        while True:
            data = await websocket.receive_text()
            user, message = data.split(":", 1)

            full_msg = add_message(user, message)
            save_message(full_msg)

            await manager.broadcast(full_msg)

    except WebSocketDisconnect:
        manager.disconnect(websocket)