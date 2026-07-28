"""
Consecutive Digits (Succession)
===============================
A GUI application that checks whether two numbers, when their digits are combined and sorted, form a run of consecutive distinct digits.

How it works:
Enter two positive integers. The app merges and sorts their digits, then tells you whether they form a 'perfect succession' of consecutive digits.

Concepts: Digit sorting, uniqueness check, consecutive-run detection, PyQt5 GUI

This is one of my high-school PyQt5 projects. The interface was built with Qt
Designer (the .ui file) and loaded at runtime. The code is kept as I originally
wrote it. To run it, keep the .py and .ui files in the same folder.
"""

from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication
import numpy as np

def tri(ch):
    ch1=""
    T=np.array([int]*len(ch))
    for i in range(len(ch)):
        T[i]=int(ch[i])
    b=True
    while b==True:
        b=False
        for i in range(len(ch)-1):
            if T[i]>T[i+1]:
                b=True
                x=T[i]
                T[i]=T[i+1]
                T[i+1]=x
    for i in range(len(ch)):
       ch1+=str(T[i])
    return ch1
def distinct(ch):
    r=0
    for i in range(len(ch)):
        ch1=ch[:i]+ch[i+1::]
        if ch1.find(ch[i])!=-1:
            r+=1
    return r==0
def pas(ch):
    r=0
    for i in range(len(ch)-1):
        if int(ch[i+1])!=int(ch[i])+1:
            r+=1
    return r==0
        
def verifier(m,n):
    ch=str(m)+str(n)
    ch=tri(ch)
    if distinct(ch)==False:
        return False
    else:
        return pas(ch)
def play():
    m=windows.ln1.text()
    n=windows.ln2.text()
    if m.isdigit()==False or n.isdigit()==False:
        msg="Veuillez introduire 2entiers positifs"
        windows.aff.setText(msg)
        if m.isdigit()==False and n.isdigit()==True:
            windows.ln1.clear()
            windows.ln1.setFocus()
        elif n.isdigit()==False and m.isdigit()==True:
            windows.ln2.clear()
            windows.ln2.setFocus()
        else:
            windows.ln1.clear()
            windows.ln1.setFocus()
            windows.ln2.clear()
    else:
        if verifier(m,n)==True:
            msg=str(m)+" et "+str(n)+" forment une succession parfaite"
        else:
            msg=str(m)+" et "+str(n)+" ne forment pas une succession parfaite"
        windows.aff.setText(msg)

app = QApplication([])
windows = loadUi("InterfaceSuccessionbac238h.ui")
windows.show()
windows.ln1.setFocus()
windows.verifier.clicked.connect (play)

app.exec_()