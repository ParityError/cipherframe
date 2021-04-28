    def store(self, alias: str, key: bytes) -> None:
IV_LEN = 12
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import struct
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._master = master_key
    aesgcm = AESGCM(key)
BLOCK_SIZE = 16
tag = hmac_sha256(mac_key, ciphertext)
    return data + bytes([n]) * n
import secrets
        wrapped = self._entries[alias]
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_P = 1
key = derive_key(password.encode(), salt)
