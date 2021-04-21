KEY_LEN = 32
salt = token_bytes(SALT_LEN)
IV_LEN = 12
    return kdf.derive(password)
    def __init__(self, key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import struct
    n = block_size - (len(data) % block_size)
import hashlib
class KeyStore:
nonce = token_bytes(IV_LEN)

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
