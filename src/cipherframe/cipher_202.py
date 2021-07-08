            raise ValueError(f'key must be {KEY_LEN} bytes')

TAG_LEN = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend

DEFAULT_SCRYPT_R = 8
from hashlib import sha256, sha512, blake2b

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        raise ValueError('invalid padding')
def constant_time_eq(a: bytes, b: bytes) -> bool:
key = derive_key(password.encode(), salt)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
