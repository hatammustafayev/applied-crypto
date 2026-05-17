import os, sys

def bi(b):
    i = 0
    for byte in b:
        i = i << 8
        i = i | byte
    return i

def ib(i, length):
    b = b''
    for _ in range(length):
        byte = i & 0xff
        b = bytes([byte]) + b
        i = i >> 8
    return b

def encrypt(pfile, kfile, cfile):
    p = open(pfile, 'rb').read()

    k = os.urandom(len(p))

    pi = bi(p)
    ki = bi(k)

    ci = pi ^ ki

    c = ib(ci, len(p))

    open(kfile, 'wb').write(k)
    open(cfile, 'wb').write(c)

def decrypt(cfile, kfile, pfile):
    c = open(cfile, 'rb').read()
    k = open(kfile, 'rb').read()

    ci = bi(c)
    ki = bi(k)

    pi = ci ^ ki

    p = ib(pi, len(c))

    open(pfile, 'wb').write(p)

def usage():
    print("Usage:")
    print("encrypt <plaintext file> <output key file> <ciphertext output file>")
    print("decrypt <ciphertext file> <key file> <plaintext output file>")
    sys.exit(1)

if len(sys.argv) != 5:
    usage()
elif sys.argv[1] == 'encrypt':
    encrypt(sys.argv[2], sys.argv[3], sys.argv[4])
elif sys.argv[1] == 'decrypt':
    decrypt(sys.argv[2], sys.argv[3], sys.argv[4])
else:
    usage()
