"""
Prime Combinations Finder
=========================
A small GUI application that extracts all the digits from a text string, then finds every substring of those digits that forms a prime number, and displays them sorted.

How it works:
Enter a string containing digits (e.g. "543etg27w6"). The app pulls out the digits, tests every possible sub-number for primality, and lists the prime ones in order.

Concepts: String parsing, primality testing, selection sort, PyQt5 GUI

This is one of my high-school PyQt5 projects. The interface was built with Qt
Designer (the .ui file) and loaded at runtime. The code is kept as I originally
wrote it. To run it, keep the .py and .ui files in the same folder.
"""

from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication
from numpy import array
def extraire(ch):
    ch1=""
    for i in range(len(ch)):
        if ch[i].isdigit(): #if "0"<=ch[i]<="9":
            ch1=ch1+ch[i]
    return ch1
#print(extraire("xkl1524hh56"))
def premier(x):
    nb=0
    for i in range(1,x+1):
        if x%i==0:
            nb=nb+1
    return nb==2
#print(premier(29))
def tri(t,n):
    for i in range(n-1):
        pmin=i
        for j in range(i+1,n):
            if t[j]<t[pmin]:
                pmin=j
        t[i],t[pmin]=t[pmin],t[i]
"""
#test tri
n=5
t=[15,8,20,3,17]
tri(t,n)
print(t)
"""
def combinaison(ch):
    ch=extraire(ch)
    n=0
    t=array([int]*100)
    for a in range(len(ch)):
        for b in range(a+1,len(ch)+1):
            if premier(int(ch[a:b])):
                t[n]=int(ch[a:b])
                n=n+1
    tri(t,n)
    ch1=""
    for i in range(n):
        ch1=ch1+str(t[i])+"  "
    return ch1
#print(combinaison("543etg27w6"))
def play():
    ch=window.l1.text()
    if extraire(ch)=="":
        msg="votre chaine ne contient pas des chiffres"
    elif combinaison(ch)=="":
        msg="pas de nombres premiers"
    else:
        msg=combinaison(ch)
    window.l2.setText(msg)
    
app = QApplication([])
window = loadUi("interfacejeu.ui")
window.show()
window.b1.clicked.connect (play)
app.exec()    
    
    
    
    
    
    
    
    
