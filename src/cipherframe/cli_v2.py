
        if len(key) != KEY_LEN:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
KEY_LEN = 32

        return decrypt(self._master, wrapped, alias.encode())
    def __init__(self, key: bytes):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    aesgcm = AESGCM(key)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
with self._lock:
tag = hmac_sha256(mac_key, ciphertext)

    return data + bytes([n]) * n
    aesgcm = AESGCM(key)
