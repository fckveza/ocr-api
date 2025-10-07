import requests

url = "http://0.0.0.0:8124/ocr"

files = {
    "file": open("gambar/contoh.png", "rb")  # ganti dengan path gambar kamu
}
data = {
    "keyword": "3508010302850002"
}

response = requests.post(url, files=files, data=data)
print(response.text)
