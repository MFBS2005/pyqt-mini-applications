"""
Array Search Game
=================
A GUI game where you build a small array of 5-letter words, then the program generates a random word and searches whether it exists in your array.

How it works:
Add up to 5 words (each exactly 5 uppercase letters). Press search: the app generates a random word and tells you whether it appears in your list.

Concepts: Arrays, linear search, random generation, input validation, PyQt5 GUI

This is one of my high-school PyQt5 projects. The interface was built with Qt
Designer (the .ui file) and loaded at runtime. The code is kept as I originally
wrote it. To run it, keep the .py and .ui files in the same folder.
"""

from random import *
from numpy import*
from PyQt5.QtWidgets import QApplication
from PyQt5.uic import loadUi
def generer():
    ch=""
    for i in range(5):
        ch=ch+chr(randint(65,90))
    return ch
def former(n,T):
    ch="|"
    for i in range(n):
        ch=ch+T[i]+"|"
    return ch
def ferme():
    fenetre.close()
def ajouter():
    global n
    ch=fenetre.Ti.text()
    nb=0
    for i in range(len(ch)):
        if "A"<=ch[i]<="Z" :
            nb+=1
    if nb==len(ch) and nb==5:
        if n==5:
            fenetre.res.setText("ne pas dépasser 5 mots")
            fenetre.num.setText("T[4]")
        else:
            T[n]=ch
            n=n+1
            fenetre.res.clear()
            fenetre.num.setText("T["+str(n)+"]")
        
    else:
        fenetre.res.setText("Erreur!le mot est formé de 5 majuscules")
        
    fenetre.Ti.clear()
    fenetre.Ti.setFocus()
def chercher():
    global n
    mot=generer()
    ch1=former(n,T)
    ok=False
    for i in range(n):
        if T[i]==mot:
            ok=True
    if ok:
        fenetre.res.setText(mot+" existe dans  ")
        fenetre.rest.setText(ch1)
    else:
        fenetre.res.setText(mot+" n'existe pas dans ")
        fenetre.rest.setText(ch1)
def rejouer():
    global n
    fenetre.res.clear()
    fenetre.rest.clear()
    fenetre.Ti.clear()
    fenetre.Ti.setFocus()
    T=array([""]*n)
    n=0
    fenetre.num.setText("T[0]")
app = QApplication([])
fenetre = loadUi("interfacerecherche.ui")
fenetre.show()
T=array([str]*5)
n=0
fenetre.ajouter.clicked.connect(ajouter)
fenetre.chercher.clicked.connect(chercher)
fenetre.rejouer.clicked.connect(rejouer)
fenetre.fermer.clicked.connect(ferme)
app.exec()