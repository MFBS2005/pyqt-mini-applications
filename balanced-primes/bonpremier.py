"""
Balanced Primes
===============
A GUI application that finds 'balanced primes' inside a number: primes p whose square is larger than the product of the previous and next prime.

How it works:
Enter a sequence of digits (3 to 8 long). The app checks every sub-number and keeps the ones that are balanced primes, then shows them sorted.

Concepts: Primality testing, previous/next prime search, bubble sort, PyQt5 GUI

This is one of my high-school PyQt5 projects. The interface was built with Qt
Designer (the .ui file) and loaded at runtime. The code is kept as I originally
wrote it. To run it, keep the .py and .ui files in the same folder.
"""

from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication
from numpy import*

def premier(x):
    r=0
    for i in range(1,x//2+1):
        if x%i==0:
            r+=1
    return r==1
def precedent(x):
    x-=1
    while not premier(x):
        x-=1
    return x
def suivant(x):
    x+=1
    while not premier(x):
        x+=1
    return x
def bp(x):
    return premier(x) and x*x>precedent(x)*suivant(x)
def tri(t,n):
    b=True
    while b==True:
        b=False
        for i in range(n-1):
            if t[i+1]<t[i]:
                b=True
                t[i],t[i+1]=t[i+1],t[i]
    
def conbin(ch):
    t=array([int]*100)
    n=0
    for i in range(0,len(ch)):
        for j in range(i+1,len(ch)+1):
            if int(ch[i:j])>2 and bp(int(ch[i:j])):
                t[n]=int(ch[i:j])
                n+=1
    tri(t,n)
    res=""
    for i in range(n):
        res+=str(t[i])+" "
    return res+" "+str(n)+"nombres bon premiers"

        
def play():
    ch=windows.ln.text()
    if not (ch.isdigit() and 3<=len(ch)<=8):
        msg="données invalides"
    else:
        msg=conbin(ch)
    windows.aff.setText(msg)
def reinitialiser_click():
    windows.ln.clear()
    windows.aff.clear()


app = QApplication([])
windows = loadUi("Interfacebonpremier.ui")
windows.show()
windows.chercher.clicked.connect ( play )
windows.reinitialiser.clicked.connect ( reinitialiser_click )

app.exec_()