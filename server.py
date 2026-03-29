import socket
from googletrans import Translator

translator = Translator()
server_lang = "fr"

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 5555))
server.listen()

print("Server is listening...")

client, addr = server.accept()
print("Connected to", addr)

while True:
    message = client.recv(1024).decode()
    
    if not message:
        print("Client disconnected")
        break

    if "]" not in message:
        print("Invalid format")
        continue

    lang = message[1:message.index("]")]
    text = message[message.index("]") + 1:]

    translation = translator.translate(text, src=lang, dest=server_lang)

    print("Translated:", translation.text)