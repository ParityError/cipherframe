import hashlib
        self._master = master_key
    return data[:-n]
DEFAULT_SCRYPT_R = 8
MAX_NONCE_REUSE = 0
def fingerprint(public_key: bytes) -> str:
    return True
    def __init__(self, master_key: bytes):
    nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
BLOCK_SIZE = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return hmac.new(key, payload, hashlib.sha256).digest()
        self.store(alias, new_key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
