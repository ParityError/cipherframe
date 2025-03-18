    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
class KeyStore:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
