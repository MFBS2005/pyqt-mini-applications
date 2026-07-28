"""
Decryption Game
===============
A GUI game about encoding and decoding: you build a list of numbers (1 to 26), the app encodes them, and then reveals the corresponding letters when decrypted.

How it works:
Enter numbers between 1 and 26 (up to 7). Display the encoded sequence, then decrypt it to reveal the letters each number maps to (1=A, 2=B, ...).

Concepts: Number-to-letter mapping, arrays, game state, input validation, PyQt5 GUI

This is one of my high-school PyQt5 projects. The interface was built with Qt
Designer (the .ui file) and loaded at runtime. The code is kept as I originally
wrote it. To run it, keep the .py and .ui files in the same folder.
"""

from random import *
from numpy import*
from PyQt5.QtWidgets import QApplication
from PyQt5.uic import loadUi
def fermer():
    window.close()
def verif(x):
    if x.isdigit()==False:
        return False
    elif not 1<=int(x)<=26:
        return False
    else:
        return True
def ajouter():
    global n
    global msg
    global msg2
    x=window.l1.text()
    if h==0: 
        if verif(x)==True:
            if n<7:
                T[n]=int(x)
                n+=1
                if n<7:
                    msg="T["+str(n)+"]"
                    window.tab.setText(msg)
                    window.l1.clear()
                    window.l1.setFocus()
                    msg2="donnez un entier entre 1 et 26"
                    window.ecran.setText(msg2)
                else:
                    window.l1.clear()
                    msg2="taille maximale du tableau atteinte!"
                    window.ecran.setText(msg2)
            else:
                window.l1.clear()
                msg2="taille maximale du tableau atteinte!"
                window.ecran.setText(msg2)
                
        else:
            if n<7:
                msg2="entrée invalide;Veuillez réessayer!"
                window.ecran.setText(msg2)
                window.l1.clear()
                window.l1.setFocus()
            else:
                window.l1.clear()
                msg2="taille maximale du tableau atteinte!"
                window.ecran.setText(msg2)
    else:
        window.l1.clear()
        window.ecran.setText("le mot a déja été constitué et décrypté!")
            
def creer():
    c=""
    for i in range(n):
        c=c+str(T[i])+"/"
    c=c[:(len(c)-1)]
    return c
    
def afficher():
    global ch
    global h
    ch=creer()
    if ch!="":
        window.l1.clear()
        window.tab.clear()
        window.ecran.setText(ch)
    else:
        window.l1.clear()
        window.l1.setFocus()
        window.ecran.setText("données insuffusantes!Veuillez remplir le tableau")
        
    
def trouver():
    global h
    if n!=0:
        r=""
        for i in range(n):
            r=r+chr(T[i]+64)
        window.ecran.setText(r)
        h+=1
    else:
        window.l1.clear()
        window.l1.setFocus()
        window.ecran.setText("données insuffusantes!Veuillez remplir le tableau")
def rejouer():
    global h
    global ch
    global n
    global msg
    global msg2
    h=0
    ch=""
    n=0
    window.l1.clear()
    window.l1.setFocus()
    msg="T["+str(n)+"]"
    msg2="donnez un entier entre 1 et 26"
    window.ecran.setText(msg2)
    window.tab.setText(msg)
    T=array([int]*7)

h=0
ch=""
n=0
msg="T["+str(n)+"]"
msg2="donnez un entier entre 1 et 26"
T=array([int]*7)
app = QApplication([])
window = loadUi("interfacecryptage.ui")
window.show()
window.tab.setText(msg)
window.ecran.setText(msg2)
window.l1.setFocus()
window.ajouter.clicked.connect(ajouter)
window.trouver.clicked.connect(trouver)
window.afficher.clicked.connect(afficher)
window.fermer.clicked.connect(fermer)
window.rejouer.clicked.connect(rejouer)
app.exec()