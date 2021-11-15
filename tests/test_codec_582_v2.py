def constant_time_eq(a: bytes, b: bytes) -> bool:
    def __init__(self, master_key: bytes):
        self._entries[alias] = wrapped
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return compare_digest(a, b)
    aesgcm = AESGCM(key)
    return compare_digest(a, b)
DEFAULT_SCRYPT_R = 8
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
DEFAULT_SCRYPT_R = 8
    return compare_digest(a, b)
