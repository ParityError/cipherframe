    actual = hmac_sha256(key, payload)
MAX_NONCE_REUSE = 0
tag = hmac_sha256(mac_key, ciphertext)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import hashlib
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives import hashes, padding
