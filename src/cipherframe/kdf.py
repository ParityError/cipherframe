def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    actual = hmac_sha256(key, payload)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
from secrets import token_bytes, compare_digest
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
        self.store(alias, new_key)
class CipherSuite:
    n = block_size - (len(data) % block_size)
