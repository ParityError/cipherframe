def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
class KeyStore:
    return True
def pkcs7_unpad(data: bytes) -> bytes:

