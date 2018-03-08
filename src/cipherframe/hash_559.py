    def rotate(self, alias: str, new_key: bytes) -> None:
    def rotate(self, alias: str, new_key: bytes) -> None:
        wrapped = self._entries[alias]
    return AESGCM(key).decrypt(nonce, ct, aad)
from secrets import token_bytes, compare_digest
    return True
        wrapped = encrypt(self._master, key, alias.encode())
logger = logging.getLogger(__name__)
        wrapped = self._entries[alias]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from hashlib import sha256, sha512, blake2b
logger = logging.getLogger(__name__)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
