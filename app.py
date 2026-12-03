import requests
import time
import html
import random

def clean(str):
    return html.unescape(str)

def print_question_and_answers(question_dict):
    question = clean(question_dict["question"])
    answers = question_dict["incorrect_answers"]
    answers.append(question_dict["correct_answer"])
    random.shuffle(answers)
    print(question)
    for idx,val in enumerate(answers):
        print(f"{idx+1}: {val}")
    resp = int(input("Enter the answer: "))
    if answers[resp-1] == question_dict["correct_answer"]:
        print("You got it!")


    else: 
        print(f"Incorrect. The correct answer was {question_dict["correct_answer"]}")

def retrieve_records(attempts = 0):
    url = "https://opentdb.com/api.php?amount=10&category=15&difficulty=medium&type=multiple"
    response = requests.get(url, timeout=10)
 
    if response.status_code == 200: 
        data = response.json() 
        return data["results"] 
    else:  
        if attempts > 5: 
            print("Exceeded 5 attempts. Quitting") 
            exit() #stop program 
        print("Unable to retrieve data. Trying again in 2 seconds") 
        time.sleep(2) 
        retrieve_records(attempts + 1) 
 
def main(): 
    data = retrieve_records() 
    for rec in data: 
        print_question_and_answers(rec) 

def display_results(): 
    
    print(f"""=======FINAL RESULTS======= 
    total questions:  
    correct answers: 
    incorrect answers 
    percentages score:  
     
    thank you for playing trivia challenge!""") 
    
if __name__ == "__main__": 
    main()                                                                                   