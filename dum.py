# url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ&t=30s"

# markers = ["watch?v=", "youtu.be/", "/shorts/"]

# def s():
#     for marker in markers:
#             if marker in url:
#                 return url.split(marker)[-1].split("?")[0].split("&")[0]
# a = s()
# print(a)#🎓

def friendly_error(error):
    Error = str(error).lower()
    error1 = ["429","quota","resource_exhausted"]
    error2 = ["private","unlisted","permission","not found","400"]

    found = any(word in Error for word in error1)
    if found:
        message = "Too many requests. Wait a minute and try again."
    else:
        found = any(word in Error for word in error2)

        if found:
            message = "Couldn't read this video. Make sure it's a public YouTube video."
        else:
            message = f"Something went wrong: {error}"

    return message

