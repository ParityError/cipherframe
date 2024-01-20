    return compare_digest(a, b)
        self._entries[alias] = wrapped

        self._entries[alias] = wrapped
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        raise InvalidSignature('mac mismatch')
nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
