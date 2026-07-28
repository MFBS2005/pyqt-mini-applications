"""
Caesar Cipher
=============
A GUI application that encrypts a sentence using a shifting Caesar-style cipher, where the shift grows with each word.

How it works:
Enter a sentence in uppercase letters (20 to 200 characters). The app validates the input and returns the encrypted text.

Concepts: Character/ASCII arithmetic, modular wrap-around, input validation, PyQt5 GUI

This is one of my high-school PyQt5 projects. The interface was built with Qt
Designer (the .ui file) and loaded at runtime. The code is kept as I originally
wrote it. To run it, keep the .py and .ui files in the same folder.
"""

from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication

def verif(ch):
    nb=0
    if not 20<=len(ch)<=200:
        nb+=1
    else:
        ch=ch+"A"
        for i in range(len(ch)-1):
            if ch[i]!=" " and not "A"<=ch[i]<="Z":
                nb+=1
            elif ch[i]==" " and ch[i]==ch[i+1]:
                nb+=1
            else:
                nb+=0
        ch=ch[:len(ch)-1]
    return nb==0


def reinitialiser_click():
    pass
def cryptage(ch):
    ch1=""
    p=0
    if ch[0]!=" ":
        p=1
    for i in range(len(ch)):
        if ch[i]==" ":
            ch1+=" "
            p+=1
        else:
            x=chr(ord(ch[i])+p)
            if "A"<=ch[i]<="Z" and x>"Z":
                x=chr(ord("a")+(ord(x)-ord("A"))%26)
            elif "a"<=ch[i]<="Z" and x>"Z":
                x=chr(ord("A")+(ord(x)-ord("A"))%26)
            ch1=ch1+x
    return ch1
def crypter_click():
    ch=windows.ln.text()
    if not verif(ch):
        msg="chaine invalide"
    else:
        msg=cryptage(ch)
    windows.aff.setText(msg)
                      
def fermer_click():
    pass


app = QApplication([])
windows = loadUi("cryptage.ui")
windows.show()
windows.reinitialiser.clicked.connect ( reinitialiser_click )
windows.crypter.clicked.connect ( crypter_click )
windows.fermer.clicked.connect ( fermer_click )

app.exec_()