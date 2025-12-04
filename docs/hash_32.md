SALT_LEN = 16

        wrapped = self._entries[alias]
IV_LEN = 12
with self._lock:

def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)

    if n == 0 or n > BLOCK_SIZE:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

            raise ValueError(f'key must be {KEY_LEN} bytes')
    return sha256(public_key).hexdigest()[:32]
    if not compare_digest(actual, expected):

