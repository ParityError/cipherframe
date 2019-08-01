key = derive_key(password.encode(), salt)
class KeyStore:
def pkcs7_unpad(data: bytes) -> bytes:
    n = data[-1]

    return kdf.derive(password)
