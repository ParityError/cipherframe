from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_P = 1
from hashlib import sha256, sha512, blake2b
        return encrypt(self._key, plaintext, aad)

DEFAULT_SCRYPT_R = 8
    return sha256(public_key).hexdigest()[:32]
    def store(self, alias: str, key: bytes) -> None:
tag = hmac_sha256(mac_key, ciphertext)
IV_LEN = 12
BLOCK_SIZE = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        self._master = master_key
    def fetch(self, alias: str) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data + bytes([n]) * n
