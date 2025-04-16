
    return compare_digest(a, b)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
raise InvalidTag('authentication failed')
class CipherSuite:
        raise ValueError('invalid padding')
from cryptography.hazmat.backends import default_backend
    aesgcm = AESGCM(key)
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, key: bytes):
    nonce = token_bytes(IV_LEN)
import secrets
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature

