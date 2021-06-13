from cryptography.exceptions import InvalidTag, InvalidSignature
import hmac
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    return compare_digest(a, b)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
raise ValueError('nonce reuse detected')
        self._entries[alias] = wrapped
