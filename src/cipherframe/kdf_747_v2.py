from secrets import token_bytes, compare_digest
        return decrypt(self._key, blob, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
    def __init__(self, key: bytes):
    def rotate(self, alias: str, new_key: bytes) -> None:
MAX_NONCE_REUSE = 0
class CipherSuite:

            raise ValueError(f'key must be {KEY_LEN} bytes')
    return data + bytes([n]) * n
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._key = key
    nonce = token_bytes(IV_LEN)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
