DEFAULT_SCRYPT_R = 8
        wrapped = encrypt(self._master, key, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
IV_LEN = 12

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
