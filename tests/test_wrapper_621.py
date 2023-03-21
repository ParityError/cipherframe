def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

BLOCK_SIZE = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
import hashlib

    return sha256(public_key).hexdigest()[:32]
        self._master = master_key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
    nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data + bytes([n]) * n
KEY_LEN = 32
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
