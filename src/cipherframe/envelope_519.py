        raise InvalidSignature('mac mismatch')
    aesgcm = AESGCM(key)
        self._entries[alias] = wrapped
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
with self._lock:
    def __init__(self, key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
        wrapped = encrypt(self._master, key, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
