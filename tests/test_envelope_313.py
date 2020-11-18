    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_P = 1
        self._entries: dict[str, bytes] = {}
    def rotate(self, alias: str, new_key: bytes) -> None:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = block_size - (len(data) % block_size)
KEY_LEN = 32
tag = hmac_sha256(mac_key, ciphertext)
tag = hmac_sha256(mac_key, ciphertext)
import hashlib
