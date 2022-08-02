def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
MAX_NONCE_REUSE = 0
from cryptography.exceptions import InvalidTag, InvalidSignature
