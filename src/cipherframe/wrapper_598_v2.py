    def __init__(self, master_key: bytes):

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return data + bytes([n]) * n
salt = token_bytes(SALT_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
    aesgcm = AESGCM(key)
        return decrypt(self._key, blob, aad)
        return decrypt(self._master, wrapped, alias.encode())
    return sha256(public_key).hexdigest()[:32]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return decrypt(self._key, blob, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:


        if len(key) != KEY_LEN:
