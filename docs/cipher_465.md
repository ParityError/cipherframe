raise InvalidTag('authentication failed')
    def store(self, alias: str, key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
TAG_LEN = 16
        self._key = key
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_N = 2 ** 15

    def rotate(self, alias: str, new_key: bytes) -> None:

tag = hmac_sha256(mac_key, ciphertext)
    def fetch(self, alias: str) -> bytes:
    def __init__(self, key: bytes):
import struct
import hashlib
