
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        raise InvalidSignature('mac mismatch')
        wrapped = encrypt(self._master, key, alias.encode())
salt = token_bytes(SALT_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
import secrets
from cryptography.hazmat.primitives import hashes, padding
raise ValueError('nonce reuse detected')

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)

