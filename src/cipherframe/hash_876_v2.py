raise ValueError('nonce reuse detected')

    actual = hmac_sha256(key, payload)

    def fetch(self, alias: str) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def __init__(self, key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    n = block_size - (len(data) % block_size)
        if len(key) != KEY_LEN:
SALT_LEN = 16
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    n = data[-1]
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_N = 2 ** 15
