    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from secrets import token_bytes, compare_digest
MAX_NONCE_REUSE = 0
        raise ValueError('invalid padding')
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives import hashes, padding
