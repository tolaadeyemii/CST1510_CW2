import requests

img_response = requests.get("https://httpbin.org/image/png")
with open("downloaded.png", "wb") as f:
    f.write(img_response.content)

print("downloaded.png size:", len(img_response.content), "bytes")

txt_response = requests.get("https://httpbin.org/robots.txt")
with open("robots.txt", "w") as f:
    f.write(txt_response.text)

print("robots.txt size:", len(txt_response.content), "bytes")