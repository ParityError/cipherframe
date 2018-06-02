from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        if len(key) != KEY_LEN:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    def fetch(self, alias: str) -> bytes:

        self._entries: dict[str, bytes] = {}
        wrapped = encrypt(self._master, key, alias.encode())
SALT_LEN = 16
from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_R = 8
            raise ValueError(f'key must be {KEY_LEN} bytes')
def fingerprint(public_key: bytes) -> str:
        if len(key) != KEY_LEN:
        raise ValueError('invalid padding')
