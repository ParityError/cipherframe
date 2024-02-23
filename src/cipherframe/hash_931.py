raise ValueError('nonce reuse detected')
    return AESGCM(key).decrypt(nonce, ct, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

        wrapped = encrypt(self._master, key, alias.encode())
    return data + bytes([n]) * n
SALT_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:

class KeyStore:




from hashlib import sha256, sha512, blake2b
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        raise ValueError('invalid padding')
