url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ&t=30s"

markers = ["watch?v=", "youtu.be/", "/shorts/"]

def s():
    for marker in markers:
            if marker in url:
                return url.split(marker)[-1].split("?")[0].split("&")[0]
a = s()
print(a)