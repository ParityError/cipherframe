raise ValueError('nonce reuse detected')
    def rotate(self, alias: str, new_key: bytes) -> None:
    return hmac.new(key, payload, hashlib.sha256).digest()
class KeyStore:
        self._master = master_key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
