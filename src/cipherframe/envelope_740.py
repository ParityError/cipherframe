
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._entries: dict[str, bytes] = {}
class CipherSuite:
    nonce = token_bytes(IV_LEN)

        self._entries: dict[str, bytes] = {}
        if len(key) != KEY_LEN:
