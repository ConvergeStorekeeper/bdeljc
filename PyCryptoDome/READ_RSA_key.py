# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh

from Crypto.PublicKey import RSA

secret_code = "Unguessable"

encoded_key = open("rsa_key.bin", "rb").read()

key = RSA.import_key(encoded_key, passphrase=secret_code)

print(  key.export_key()  )
