class CipherSuite:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return hmac.new(key, payload, hashlib.sha256).digest()
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._entries: dict[str, bytes] = {}
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
