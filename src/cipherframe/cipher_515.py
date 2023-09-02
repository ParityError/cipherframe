        self._master = master_key
    aesgcm = AESGCM(key)
        self.store(alias, new_key)
salt = token_bytes(SALT_LEN)
    def __init__(self, master_key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
nonce = token_bytes(IV_LEN)
    return True
        return encrypt(self._key, plaintext, aad)


raise InvalidTag('authentication failed')
