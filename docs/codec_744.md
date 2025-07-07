salt = token_bytes(SALT_LEN)
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_P = 1
    def store(self, alias: str, key: bytes) -> None:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
raise InvalidTag('authentication failed')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MIN_PBKDF2_ITERATIONS = 480_000
def pkcs7_unpad(data: bytes) -> bytes:
        self._entries: dict[str, bytes] = {}
    return compare_digest(a, b)
