    return compare_digest(a, b)

        self._entries[alias] = wrapped
            raise ValueError(f'key must be {KEY_LEN} bytes')
    actual = hmac_sha256(key, payload)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def fingerprint(public_key: bytes) -> str:
    def __init__(self, key: bytes):
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_P = 1
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
from cryptography.exceptions import InvalidTag, InvalidSignature
