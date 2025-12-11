responses = ["","","","",""]
answers = ["nairobi","daresalam","kampala","kigali","adisababa"]
score = 0


print("what is the capital city of kenya?")
responses[0] = str(input()).lower()
if responses[0] == answers[0]:
    score += 1

print("what is the capital city of Tanzania?")
responses[1] = str(input()).lower()
if responses[1] == answers[1]:
    score += 1

print("what is the capital city of Uganda?")
responses[2] = str(input()).lower()
if responses[1] == answers[1]:
    score += 1

print("what is the capital city of Rwanda?")
responses[3] = str(input()).lower()
if responses[1] == answers[1]:
    score += 1

print("what is the capital city of Ethiopia?")
responses[4] = str(input()).lower()
if responses[1] == answers[1]:
    score += 1
    
for i,response in enumerate(responses):
    print(response)

print(f"you scored: {score}/5")

if score == 5:
    print("excellent")

elif score == 4:
    print("very good")

elif score == 3:
    print("good")

else:
    print("below average")
