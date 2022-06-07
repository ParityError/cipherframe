    if not compare_digest(actual, expected):
    return AESGCM(key).decrypt(nonce, ct, aad)
import secrets

    def __init__(self, master_key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    nonce = token_bytes(IV_LEN)
        return decrypt(self._master, wrapped, alias.encode())
raise ValueError('nonce reuse detected')
        self.store(alias, new_key)
