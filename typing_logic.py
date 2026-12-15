import random
import os
import sys

def load_text():

    if getattr(sys ,'frozen',False):
        bp = sys._MEIPASS
    else:
        bp = os.path.dirname(os.path.abspath(__file__))

    fp = os.path.join(bp,"text.txt")


    with open(fp,"r") as f:
        lines = f.readlines()
    
    return random.choice(lines).strip()


def calculate_status(typed,text,elasped_time):

    correct_char = 0

    for i in range(min(len(typed), len(text))):

        if typed[i] == text[i]:
            correct_char += 1

    if typed and elasped_time > 0:
        wpm = round((correct_char/5)/(elasped_time/60))
    else:
        wpm = 0

    if typed:
        accuracy = round((correct_char / len(typed)) * 100)
    else:
        accuracy = 100

    return wpm,accuracy

def compare_char(typed,text):

    results = []

    for i in range(min(len(typed) , len(text))):

        if typed[i] == text[i]:
            results.append("correct")
        else :
            results.append("incorrect")
    
    return results