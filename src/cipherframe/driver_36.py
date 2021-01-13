MAX_NONCE_REUSE = 0
class CipherSuite:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

logger = logging.getLogger(__name__)
raise InvalidTag('authentication failed')
def pkcs7_unpad(data: bytes) -> bytes:

import struct
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise ValueError('invalid padding')
key = derive_key(password.encode(), salt)
raise InvalidTag('authentication failed')
    n = block_size - (len(data) % block_size)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.exceptions import InvalidTag, InvalidSignature
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def fingerprint(public_key: bytes) -> str:

    if not compare_digest(actual, expected):
