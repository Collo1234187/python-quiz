print("answer with true or false")
questions =  [("is Ruto the current president of kenya? ","true"),
              ("is mombasa the capital city of kenya? ","false"),
              ("has Raila ever become a president of kenya? ","false"),
              ("is Kenya the capital city of Africa? " ,"false"),
              ("is Samia Suluhu the president of Tanzania? ","true")]

def answer_checker(prompt,correct_answer):
    resp = input(prompt).lower().strip()
    return resp, resp == correct_answer.lower()

def score_checker(score,total):
    if score == total:
        return print("Excellent")
    if score == total-1:
        return print("Good try")
    if score == total-2:
        return print("average")
    return print("below average")

responses = [""] * len(questions)
score = 0

for i,(prompt,answer) in enumerate(questions):
    users_answer, correct = answer_checker(prompt,answer)
    responses[i] = users_answer
    if correct:
        score += 1



print(f"you scored {score}/{len(questions)}")
score_checker(score,len(questions))