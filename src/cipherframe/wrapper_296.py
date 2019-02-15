MAX_NONCE_REUSE = 0
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._entries[alias] = wrapped
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
    if not compare_digest(actual, expected):
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._master = master_key
        return encrypt(self._key, plaintext, aad)
    if n == 0 or n > BLOCK_SIZE:
