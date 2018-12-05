from secrets import token_bytes, compare_digest
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def __init__(self, master_key: bytes):
    return sha256(public_key).hexdigest()[:32]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return decrypt(self._key, blob, aad)
