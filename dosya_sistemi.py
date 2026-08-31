import os

def ac(file,mod):
    return open(file,mod)

def oku(file):
    return file.read()

def yaz(file):
    return file.write()

ekle = [("ds_ac",ac),("ds_aç",ac),("ds_oku",oku),("ds_yaz",yaz)]