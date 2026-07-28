"""
Smith Numbers
=============
A GUI application that generates random numbers and detects which ones are Smith numbers: composite numbers where the digit sum equals the sum of the digits of their prime factors.

How it works:
Enter how many random numbers you want (between 3 and 10). The app fills the list with random values and highlights the Smith numbers among them.

Concepts: Prime factorization, digit sums, arrays, random generation, PyQt5 GUI

This is one of my high-school PyQt5 projects. The interface was built with Qt
Designer (the .ui file) and loaded at runtime. The code is kept as I originally
wrote it. To run it, keep the .py and .ui files in the same folder.
"""

from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication
from numpy import array
from random import randint
def effacer():
    window.l1.setText("")
    window.l2.clear()
    window.l3.clear()
def fermer():
    window.close()
def somme(x):
    ch=str(x)
    s=0
    for i in range(len(ch)):
        s=s+int(ch[i])
    return s
def smith(x):
    s1=somme(x)
    #facteurs premiers
    i=2 #1er facteur premier possible
    s2=0
    while x>1:
        if x%i==0:
            s2=s2+somme(i)
            x=x//i
        else:
            i=i+1
    return s1==s2
#print(smith(636))
def remplir(t,n):
    ch=""
    for i in range(n):
        t[i]=randint(4,700)
        ch=ch+str(t[i])+" | " #altgr + 6
    return ch
def resultat(t,n):
    ch=""
    for i in range(n):
        if smith(t[i]):
            ch=ch+str(t[i])+"  "
    return ch
def play():
    ch=window.l1.text()
    if not (ch.isdigit() and 3<=int(ch)<=10):
        window.l2.setText("n invalide")
        window.l3.setText("")
    else:
        n=int(ch)
        t=array([int]*n)
        ch1=remplir(t,n)
        ch2=resultat(t,n)
        window.l2.setText(ch1)
        window.l3.setText(ch2)
    
app = QApplication([])
window = loadUi("interfacesmith.ui")
window.show()
window.b1.clicked.connect(play)
window.b2.clicked.connect(effacer)
window.b3.clicked.connect(fermer)
app.exec()
