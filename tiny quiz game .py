"""this is my first tiny project to practice the loops in python the future will be great (Mohammed M Banihani)"""


#defining the questions.
questions = ("how old are u :"
             ,"whats your name :"
             ,"whats your favorate color:"
             , "your car is :"
             ,"what is your gpa :")
#defining the options. 
options=(("A. 20 ","B. 21 ","C. 22 ","D. 23 "),
         ("A. mohammed ","B. ahmed ","C. ali ","D. saad "),
         ("A. black ","B. blue ","C. green ","D. white "),
         ("A. camry ","B. rav4 ","C. escalade ","D. corolla "),
         ("A. 3.4 ","B. 4.0 ","C. 2.3 ","D. 3.2 "))
q_num=0   #the number of questions.
true=("b","a","a","c","d")#true answers.
answers=[]   #the answers the user enter's.
score=0
#displaying questions and options.
for question in questions :
    print("----------------------------------------------------------")
    print(question)
    for option in options[q_num]:
        print(option)
    answer=input("Enter your answer :").lower()
    print()
    for i in true[q_num]:
        if answer==i:
            print("----good job!----")
            score+=1
        else:
            print("----hard luck!----")
            print()
            print(f"{i} is the correct answer ")
        answers.append(answer)
    print()


    q_num+=1
#this is the output of the all program displays the model answers and the user answers and calculate the score.
print("=============================")
print("===========ANSWERS===========")
print("=============================")
print("The correct answers are :",end=" ")
for a in true :
    print(a,end=" ")
print()
print("your answers are :",end=" ")
for t in answers :
    print(t,end=" ")
print()
final_score= int(score/5 *100)
print(f"your final score is {final_score}% great job ")