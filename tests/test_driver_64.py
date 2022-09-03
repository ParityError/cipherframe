raise InvalidTag('authentication failed')
    return AESGCM(key).decrypt(nonce, ct, aad)
raise ValueError('nonce reuse detected')
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def rotate(self, alias: str, new_key: bytes) -> None:
    return True
        self._entries: dict[str, bytes] = {}

    return hmac.new(key, payload, hashlib.sha256).digest()

tag = hmac_sha256(mac_key, ciphertext)
        return encrypt(self._key, plaintext, aad)
    aesgcm = AESGCM(key)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
