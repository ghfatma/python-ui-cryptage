from PyQt5.QtWidgets import *
from PyQt5.uic import *
from numpy import array
def distinct(ch):
    test=True
    i=0
    while i<len(ch) and test:
        nb=0
        for j in range(len(ch)):
            if ch[i]==ch[j]:
                nb=nb+1
        i=i+1
        if nb!=1 :
            test=False
    return test
def verif1(ch):
    i=0
    test=True
    while i<len(ch) and test:
        if not("A"<=ch[i]<="Z"):
            test=False
        i=i+1
    return test
def verif2(ch):
    i=0
    test=True
    while i<len(ch) and test:
        if not("A"<=ch[i].upper()<="Z" or"0"<=ch[i]<="9" or ch[i]==" " or ch[i]=="\n"):
            test=False
        i=i+1
    return test
def crypt_ligne(ch,cle):
    C=len(cle)
    L=len(ch)//len(cle)
    M=array([[str()]*C]*L)
    k=0
    for i in range(L):
        for j in range(C):
            M[i,j]=ch[k]
            k=k+1
    ch1=""
    for j in range(C):
        ch1=ch1+cle[j]
        for i in range(L):
            ch1=ch1+M[i,j]
    return ch1

def sauv():
    f=open("source.txt","w")
    ch=fen.txt1.toPlainText()
    if verif2(ch):
        f.write(ch)
    else:
        QMessageBox.critical(fen,"erreur","ghalet")
    f.close()
    


def crypter():
    f=open("source.txt","r")
    f1=open("crypt.txt","w")
    cle=fen.ln.text()
    if  not (5<=len(cle)<=10 and distinct(cle) and verif1(cle)):
        QMessageBox.critical(fen,"erreur","ghalet2")
    else:    
        ch=f.readline()
        while ch!="":
            ch=ch[0:len(ch)-1]
            while len(ch)%len(cle)!=0:
                ch=ch+" "
            f1.write(crypt_ligne(ch,cle)+"\n")
            ch=f.readline() 
    f.close()
    f1.close()
    
    
def affiche():
    f1=open("crypt.txt","r")
    ch=f1.read()
    fen.txt2.setPlainText(ch)
    
  

#-------------------Exploitation de l'interface graphique-------------
app=QApplication([])
fen=loadUi("Crypter.ui")
fen.show()
fen.bt1.clicked.connect(sauv)
fen.bt2.clicked.connect(crypter)
fen.bt3.clicked.connect(affiche)
app.exec_()        

