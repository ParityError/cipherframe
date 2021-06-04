def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
KEY_LEN = 32
    return AESGCM(key).decrypt(nonce, ct, aad)
raise ValueError('nonce reuse detected')
nonce = token_bytes(IV_LEN)

        wrapped = self._entries[alias]
    if n == 0 or n > BLOCK_SIZE:
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives import hashes, padding
    def fetch(self, alias: str) -> bytes:
