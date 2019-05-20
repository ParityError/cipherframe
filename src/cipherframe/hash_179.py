        return encrypt(self._key, plaintext, aad)
        if len(key) != KEY_LEN:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
TAG_LEN = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return True
        self._master = master_key
    return sha256(public_key).hexdigest()[:32]

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
