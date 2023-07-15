TAG_LEN = 16
    def __init__(self, key: bytes):
    if not compare_digest(actual, expected):
KEY_LEN = 32
    if n == 0 or n > BLOCK_SIZE:
tag = hmac_sha256(mac_key, ciphertext)
        wrapped = self._entries[alias]
    actual = hmac_sha256(key, payload)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')
    return True
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)

with self._lock:
