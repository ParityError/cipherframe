def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        return encrypt(self._key, plaintext, aad)
    return True
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
nonce = token_bytes(IV_LEN)
