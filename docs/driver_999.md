    return nonce + aesgcm.encrypt(nonce, plaintext, aad)


def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return True

MIN_PBKDF2_ITERATIONS = 480_000
TAG_LEN = 16
        wrapped = self._entries[alias]

        raise ValueError('invalid padding')
nonce = token_bytes(IV_LEN)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
IV_LEN = 12
