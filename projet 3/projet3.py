from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication, QMessageBox, QTableWidget, QTableWidgetItem


def play1():
    ch = w.nn.text()
    if verif(ch) == False:
        QMessageBox.critical(w, 'Erreur', 'le entier est pas valide')
        return False
    if w.CB.currentText() == 'vers base 2':
        ch2 = versbase(int(ch), 2)
        w.res.setText(ch2)
    if w.CB.currentText() == 'vers base 3':
        ch2 = versbase(int(ch), 3)
        w.res.setText(ch2)
    if w.CB.currentText() == 'vers base 4 ':
        ch2 = versbase(int(ch), 4)
        w.res.setText(ch2)
    if w.CB.currentText() == 'vers base 8':
        ch2 = versbase(int(ch), 8)
        w.res.setText(ch2)
    if w.CB.currentText() == 'vers base 16':
        ch2 = versbase(int(ch), 16)
        w.res.setText(ch2)
    if w.CB.currentText() == '2 vers base 10':
        ch2 = basevers(2, ch)
        w.res.setText(ch2)
    if w.CB.currentText() == '3 vers base 10':
        ch2 = basevers(3, ch)
        w.res.setText(ch2)
    if w.CB.currentText() == '4 vers base 10':
        ch2 = basevers(4, ch)
        w.res.setText(ch2)
    if w.CB.currentText() == '8 vers base 10':
        ch2 = basevers(8, ch)
        w.res.setText(ch2)
    if w.CB.currentText() == '16 vers base 10':
        ch2 = basevers(16, ch)
        w.res.setText(ch2)


def verif(ch):
    if ch == '':
        return False
    d = '0123456789ABCDEF'
    for i in range(len(ch)):
        if d.find(ch[i]) == -1:
            return False
    return True


def verif3(ch):
    if ch == '':
        return False
    d = '01'
    for i in range(len(ch)):
        if d.find(ch[i]) == -1:
            return False
    return True


def verif2(ch):
    if ch == '':
        return False
    d = '0123456789'
    for i in range(len(ch)):
        if d.find(ch[i]) == -1:
            return False
    return True


def versbase(N, B):
    ch = ''
    while not N == 0:
        if N % B > 10:
            ch = chr(55 + N % B) + ch
            N = N // B
        else:
            ch = str(N % B) + ch
            N = N // B
    return ch


def basevers(B, ch):
    res = 0
    for i in range(len(ch)):
        if verif2(ch[i]):
            res = res * B + int(ch[i])
        else:
            res = (res * B) + (ord(ch[i]) - 55)
    return str(res)


def play2():
    w.res.clear()


def play3():
    w.res.clear()
    w.nn.clear()


def play4():
    ch = w.nn.text()
    if verif3(ch) == False:
        QMessageBox.critical(w, 'Erreur', 'le entier est pas valide (Pas compatible avec la Base 2)')
        return False
    if w.cb2.currentText() == 'vers base 10':
        ch2 = basevers(2, ch)
        w.res.setText(ch2)
    if w.cb2.currentText() == 'vers base 16':
        ch2 = basevers(2, ch)
        ch2 = versbase(int(ch2), 16)
        w.res.setText(ch2)
    if w.cb2.currentText() == 'vers base 8':
        ch2 = basevers(2, ch)
        ch2 = versbase(int(ch2), 8)
        w.res.setText(ch2)
    if w.cb2.currentText() == 'vers base 4':
        ch2 = basevers(2, ch)
        ch2 = versbase(int(ch2), 4)
        w.res.setText(ch2)
    if w.cb2.currentText() == 'vers base 3':
        ch2 = basevers(2, ch)
        ch2 = versbase(int(ch2), 3)
        w.res.setText(ch2)


app = QApplication([])
w = loadUi("projet3.ui")
w.show()
w.conv.clicked.connect(play1)
w.RE.clicked.connect(play2)
w.vid.clicked.connect(play3)
w.pb2.clicked.connect(play4)
app.exec_()
