import tkinter as tk
import asyncio
import websockets
import threading

SERVER_URL = "ws://localhost:8000/ws"

class ChatClient:
    def __init__(self, root):
        self.root = root
        self.root.title("Real-Time Chat Client")

        self.username = tk.Entry(root)
        self.username.pack()

        self.chat_box = tk.Listbox(root, width=50, height=20)
        self.chat_box.pack()

        self.message_entry = tk.Entry(root, width=40)
        self.message_entry.pack()

        self.send_button = tk.Button(root, text="Send", command=self.send_message)
        self.send_button.pack()

        self.loop = asyncio.new_event_loop()
        threading.Thread(target=self.start_loop, daemon=True).start()

    def start_loop(self):
        asyncio.set_event_loop(self.loop)
        self.loop.run_until_complete(self.connect())

    async def connect(self):
        async with websockets.connect(SERVER_URL) as websocket:
            self.websocket = websocket

            receive_task = asyncio.create_task(self.receive_messages())
            await receive_task

    async def receive_messages(self):
        while True:
            msg = await self.websocket.recv()
            self.chat_box.insert(tk.END, msg)

    def send_message(self):
        user = self.username.get()
        msg = self.message_entry.get()

        if user and msg:
            asyncio.run_coroutine_threadsafe(
                self.websocket.send(f"{user}:{msg}"),
                self.loop
            )
            self.message_entry.delete(0, tk.END)


root = tk.Tk()
app = ChatClient(root)
root.mainloop()