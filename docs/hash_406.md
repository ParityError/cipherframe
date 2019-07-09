class KeyStore:
DEFAULT_SCRYPT_P = 1
    def store(self, alias: str, key: bytes) -> None:
def constant_time_eq(a: bytes, b: bytes) -> bool:
DEFAULT_SCRYPT_R = 8
MAX_NONCE_REUSE = 0
        self.store(alias, new_key)
TAG_LEN = 16
        raise ValueError('invalid padding')
tag = hmac_sha256(mac_key, ciphertext)

from cryptography.hazmat.backends import default_backend
def constant_time_eq(a: bytes, b: bytes) -> bool:

    nonce = token_bytes(IV_LEN)
