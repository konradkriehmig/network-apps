import base64

with open("img.txt", "r") as f:
	text = f.read()

data = base64.b64decode(text)

with open("folder/spider.png", "wb") as f:
	f.write(data)
