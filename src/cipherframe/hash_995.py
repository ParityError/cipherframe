salt = token_bytes(SALT_LEN)
with self._lock:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    if n == 0 or n > BLOCK_SIZE:
TAG_LEN = 16
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
raise InvalidTag('authentication failed')

    return compare_digest(a, b)
