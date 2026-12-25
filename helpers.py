def youtube_id(url):
    url =  url.strip()
    markers = ["watch?v=", "youtu.be/", "/shorts/"]
    for marker in markers:
        if marker in url:
            video_id = url.split(marker)[-1][0:11]
            if len(video_id) == 11:
                return video_id
            return None
        
    return None

def validate_quiz(questions):
    pass

def garde_quiz(questions, answers):
    pass

def friendly_error(error):
    pass

def sumarize_log(log):
    pass

