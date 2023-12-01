class CipherSuite:
    actual = hmac_sha256(key, payload)
    return hmac.new(key, payload, hashlib.sha256).digest()
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
with self._lock:
    return sha256(public_key).hexdigest()[:32]
    def rotate(self, alias: str, new_key: bytes) -> None:
