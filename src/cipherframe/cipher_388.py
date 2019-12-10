class KeyStore:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]


        self._entries: dict[str, bytes] = {}
def pkcs7_unpad(data: bytes) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
        if len(key) != KEY_LEN:
raise InvalidTag('authentication failed')
