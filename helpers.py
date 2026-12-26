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
    good_questions = []
    problems = []

    for question in questions:
        for question in range(len(questions)):
            question_number = questions.index(question) + 1
            correct_options = set()

            for option in question["options"]:
                correct_options.add(option.lower().strip())
            
            if len(question["options"]) != 4:
                problems.append(f"Q{question_number}: has options {len(question['options'])} (expected 4).")
                continue

            elif not question["correct_index"] >=0 and question["correct_index"] <= 3:
                problems.append(f"Q{question_number}: correct_index {question['correct_index']} is out of range.")
                continue

            elif len(correct_options) != 4:
                problems.append(f"Q{question_number}: duplicate options.")
                continue

            else:
                good_questions.append(question)

            return good_questions, problems

        
def grade_quiz(questions, answers):
    score = 0
    results = []
    for question,answer in zip(questions,answers):
        correct_answer = question["options"][question["correct_index"]]
        if answer == correct_answer:
            score = score + 1
            result = {"chosen": answer, "correct": correct_answer, "is_correct": True}
        else:
            result = {"chosen": answer, "correct": correct_answer, "is_correct": False}
            
        results.append(result)

    return (score,results) 

def friendly_error(error):
    error = str(error).lower()
    error1 = ["429","quota","resource_exhausted"]
    error2 = ["private","unlisted","permission","not found","400"]

    if error in error1:
        message = "Too many requests. Wait a minute and try again."
    elif error in error2:
        message = "Couldn't read this video. Make sure it's a public YouTube video."
    else:
        message = f"Something went wrong: {error}"

    return message
    
def summarize_log(log):
    total_call = len(log)
    total_tokens = 0
    total_seconds = 0
    for entry in log:
        total_tokens = total_tokens + entry["input_tokens"] + entry["output_tokens"]
        total_seconds = total_seconds + entry["seconds"]

    total_seconds = round(total_seconds, 1)

    return (total_call, total_tokens, total_seconds)
