from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return sha256(public_key).hexdigest()[:32]
IV_LEN = 12
def fingerprint(public_key: bytes) -> str:
from secrets import token_bytes, compare_digest
    def fetch(self, alias: str) -> bytes:
BLOCK_SIZE = 16
    aesgcm = AESGCM(key)
        self._master = master_key
from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = encrypt(self._master, key, alias.encode())

