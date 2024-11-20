            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
TAG_LEN = 16

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

        raise ValueError('invalid padding')

    return True
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
