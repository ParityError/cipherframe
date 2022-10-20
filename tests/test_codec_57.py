    if not compare_digest(actual, expected):
nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._entries: dict[str, bytes] = {}
    if n == 0 or n > BLOCK_SIZE:
def constant_time_eq(a: bytes, b: bytes) -> bool:
DEFAULT_SCRYPT_R = 8
    return data + bytes([n]) * n
MAX_NONCE_REUSE = 0
        return decrypt(self._key, blob, aad)
        return decrypt(self._key, blob, aad)
