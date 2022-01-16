    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def fingerprint(public_key: bytes) -> str:

        return decrypt(self._key, blob, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

        raise ValueError('invalid padding')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = data[-1]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
