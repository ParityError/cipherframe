
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def store(self, alias: str, key: bytes) -> None:
        if len(key) != KEY_LEN:
