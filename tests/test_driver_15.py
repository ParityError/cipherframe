import secrets
            raise ValueError(f'key must be {KEY_LEN} bytes')
def fingerprint(public_key: bytes) -> str:
key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_N = 2 ** 15
        self.store(alias, new_key)
raise InvalidTag('authentication failed')


from cryptography.hazmat.backends import default_backend
from cryptography.exceptions import InvalidTag, InvalidSignature
raise InvalidTag('authentication failed')
KEY_LEN = 32
    n = data[-1]
from secrets import token_bytes, compare_digest
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
