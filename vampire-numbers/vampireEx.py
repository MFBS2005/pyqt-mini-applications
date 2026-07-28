"""
Vampire Numbers
===============
A GUI application that checks whether a number is a vampire number: a number with an even number of digits that can be written as the product of two 'fangs' using exactly its own digits.

How it works:
Enter a number with an even number of digits (at least 4). The app searches for two factors that multiply to it while together using all of its digits, and shows the factorization if found.

Concepts: Factor search, digit matching, input validation, PyQt5 GUI

This is one of my high-school PyQt5 projects. The interface was built with Qt
Designer (the .ui file) and loaded at runtime. The code is kept as I originally
wrote it. To run it, keep the .py and .ui files in the same folder.
"""

from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication
def verif1(x):
    r=0
    if x.isdigit()==False:
        r+=1
    elif not (len(x)>=4 and len(x)%2==0):
        r+=1
    else:
        r=0
    if r==0:
        return True
    else:
        return False
def verif3(x,y):
    r=0
    for i in (str(x)):
        if str(i) not in y:
            r+=1
    if r==0:
        return True
    else:
        return False
    
def verif2(x):
    global q
    s=0
    q=""
    res=0
    while len(str(s))<len(x)/2:
        s+=1
    p=s
    while len(str(p))==len(x)/2:
        p+=1
    for i in range(s,p):
        for j in range(s,p):
            if i*j==int(x) and verif3(i,str(x))==True and verif3(j,str(x))==True:
                res+=1
                q=q+str(i)+"*"+str(j)+"="+str(x)+"\n"
    return res!=0
def verifier():
    global msg
    x=window.ln.text()
    if verif1(x)==False:
        msg="veuillez donner une entrée correcte:"
        window.aff.setText(msg)
        window.ln.clear()
        window.ln.setFocus()
    else:
        if verif2(x)==True:
            msg="c'est un nbr vampire!"+q
            window.aff.setText(msg)
        else:
            msg="ce n'est pas un nbr vampire!"
            window.aff.setText(msg)
def fermer():
    window.close()
    
def annuler():
    global msg
    window.ln.clear()
    msg="donnez un nombre:"
    window.aff.setText(msg)
    window.ln.setFocus()
q=""
msg="donnez un nombre:"
app = QApplication([])
window = loadUi("vampire.ui")
window.show()
window.aff.setText(msg)
window.verifier.clicked.connect ( verifier )
window.fermer.clicked.connect ( fermer )
window.annuler.clicked.connect ( annuler)

app.exec()