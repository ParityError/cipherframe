    return True
    return data[:-n]
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise InvalidSignature('mac mismatch')
MIN_PBKDF2_ITERATIONS = 480_000

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    nonce = token_bytes(IV_LEN)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)

    return sha256(public_key).hexdigest()[:32]
raise InvalidTag('authentication failed')
with self._lock:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
