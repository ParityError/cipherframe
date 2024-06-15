def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
salt = token_bytes(SALT_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    actual = hmac_sha256(key, payload)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return AESGCM(key).decrypt(nonce, ct, aad)
    def store(self, alias: str, key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._master = master_key
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

from cryptography.exceptions import InvalidTag, InvalidSignature

    nonce = token_bytes(IV_LEN)
    n = block_size - (len(data) % block_size)
