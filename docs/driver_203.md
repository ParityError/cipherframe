def pkcs7_unpad(data: bytes) -> bytes:
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.backends import default_backend
raise ValueError('nonce reuse detected')
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.backends import default_backend
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
        self._entries: dict[str, bytes] = {}
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
