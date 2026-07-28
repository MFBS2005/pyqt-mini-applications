"""
Word Guessing Game
==================
A GUI guessing game: the program picks a random 5-letter word and the player has a limited number of attempts to guess it, letter by letter.

How it works:
The app generates a hidden 5-letter word. Fill the five boxes with uppercase letters, validate, then check your guess. You have 2 attempts before the word is revealed.

Concepts: Random word generation, per-letter validation, game state, attempts, PyQt5 GUI

This is one of my high-school PyQt5 projects. The interface was built with Qt
Designer (the .ui file) and loaded at runtime. The code is kept as I originally
wrote it. To run it, keep the .py and .ui files in the same folder.
"""

from random import *
from numpy import*
from PyQt5.QtWidgets import QApplication
from PyQt5.uic import loadUi
def verif(x):
    if len(x)!=1:
        return False
    elif not "A"<=x<="Z":
        return False
    else:
        return True
def valider():
    global tentatives
    if tentatives!=0:
        ch1=window.l1.text()
        ch2=window.l2.text()
        ch3=window.l3.text()
        ch4=window.l4.text()
        ch5=window.l5.text()
        global n
        if verif(ch1)==False:
            window.l1.clear()
            window.aff.setText("Remplir les cases vides par des majuscules!")
        else:
            n+=1
        if verif(ch2)==False:
            window.l2.clear()
            window.aff.setText("Remplir les cases vides par des majuscules!")
        else:
            n+=1
        if verif(ch3)==False:
            window.l3.clear()
            window.aff.setText("Remplir les cases vides par des majuscules!")
        else:
            n+=1
        if verif(ch4)==False:
            window.l4.clear()
            window.aff.setText("Remplir les cases vides par des majuscules!")
        else:
            n+=1
        if verif(ch5)==False:
            window.l5.clear()
            window.aff.setText("Remplir les cases vides par des majuscules!")
        else:
            n+=1
        if n!=5:
            n=0
        else:
            window.aff.setText("mot validé!")
            global ch
            ch=ch1+ch2+ch3+ch4+ch5
    else:
        msg="vous avez perdu!"+"le mot est:"+mot
        window.aff.setText(msg)
        
def creamot():
    mot=""
    for i in range(5):
        mot+=chr(randint(65,90))
    return mot
    
def verifier():
    global tentatives
    if tentatives!=0:
        global n
        global ch
        if n==5:
            if mot==ch:
                window.aff.setText("Bravo c'est correct!")
                ch=""
            else:
                tentatives-=1
                if tentatives!=0:
                    window.aff.setText("essayez encore!")
                else:
                    msg="vous avez perdu!"+"le mot est:"+mot
                    window.aff.setText(msg)
                    
                n=0
                if mot[0]!=ch[0]:
                    window.l1.clear()
                if mot[1]!=ch[1]:
                    window.l2.clear()
                if mot[2]!=ch[2]:
                    window.l3.clear()
                if mot[3]!=ch[3]:
                    window.l4.clear()
                if mot[4]!=ch[4]:
                    window.l5.clear()
                ch=""
        else:
            window.aff.setText("validez le mot d'abord!")
    else:
        msg="vous avez perdu!"+"le mot est:"+mot
        window.aff.setText(msg)
def rejouer():
    global n
    global tentatives
    global mot
    mot=creamot()
    print("mot=",mot)
    tentatives=2
    n=0
    window.l1.clear()
    window.l2.clear()
    window.l3.clear()
    window.l4.clear()
    window.l5.clear()
    window.aff.setText("donnez un mot en majuscules")
def fermer():
    window.close()
    
tentatives=2     
ch=""
n=0
mot=creamot()
print("mot=",mot)
app = QApplication([])
window = loadUi("interfacedevinezlemot.ui")
window.show()
window.aff.setText("donnez un mot en majuscules")
window.valider.clicked.connect(valider)
window.verifier.clicked.connect(verifier)
window.rejouer.clicked.connect(rejouer)
window.fermer.clicked.connect(fermer)
app.exec()