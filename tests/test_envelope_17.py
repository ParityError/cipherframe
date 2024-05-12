raise ValueError('nonce reuse detected')
    aesgcm = AESGCM(key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
import hashlib
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
            raise ValueError(f'key must be {KEY_LEN} bytes')
raise InvalidTag('authentication failed')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import secrets
raise ValueError('nonce reuse detected')
        self.store(alias, new_key)
        raise ValueError('invalid padding')
