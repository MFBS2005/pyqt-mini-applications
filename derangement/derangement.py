"""
Derangement Checker
===================
A GUI application built around derangements: permutations where no element stays in its original position. It generates a random arrangement and lets you complete it into a full derangement.

How it works:
Enter a size between 6 and 10. The app fills a table with distinct random values, then asks you to add the last element so that the whole array is a valid derangement.

Concepts: Permutations, derangements, random generation, arrays, PyQt5 GUI

This is one of my high-school PyQt5 projects. The interface was built with Qt
Designer (the .ui file) and loaded at runtime. The code is kept as I originally
wrote it. To run it, keep the .py and .ui files in the same folder.
"""

from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication
from numpy import*
import random
from random import randint
def derange(t,n):
    r=0
    ch=""
    for i in range(n):
        if t[i]!=i and ch.find(str(t[i]))==-1:
            ch+=str(t[i]) 
        else:
            r+=1
    return r==0
def play1():
    global t,n
    ch=windows.ln.text()
    if not (ch.isdigit() and 6<=int(ch)<=10 ):
        windows.aff.setText("donnée invalide")
    else:
        n=int(ch)
        t=array([int]*n)
        ch=""
        for i in range(n-1):
            t[i]=randint(0,n-1)
            while ch.find(str(t[i]))!=-1:
                t[i]=randint(0,n-1)
            ch+=str(t[i])+"|"
        windows.aff.setText(ch)
        if derange(t,n-1):
            windows.pb.setText("ajouter t["+str(n-1)+"]")
        else:
            windows.pb.setText("impossible")
        
def play2():
    ch=windows.ln3.text()
    if not ch.isdigit() and int(ch)<n :
        windows.pb.setText("derangement raté")
    else:
        t[n-1]=int(ch)
        if derange(t,n):
            windows.pb.setText("derangement")
        else:
            windows.pb.setText("derangement raté")
    


app = QApplication([])
windows = loadUi("Interfacedérangement.ui")
windows.show()
windows.remplir.clicked.connect ( play1 )
windows.pb.clicked.connect ( play2 )

app.exec_()