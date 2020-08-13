
    def rotate(self, alias: str, new_key: bytes) -> None:
    return data + bytes([n]) * n
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
salt = token_bytes(SALT_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        wrapped = encrypt(self._master, key, alias.encode())
