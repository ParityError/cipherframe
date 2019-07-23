tag = hmac_sha256(mac_key, ciphertext)
        return encrypt(self._key, plaintext, aad)
TAG_LEN = 16
BLOCK_SIZE = 16

        self._entries: dict[str, bytes] = {}
    return data[:-n]
SALT_LEN = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.exceptions import InvalidTag, InvalidSignature
    def fetch(self, alias: str) -> bytes:
    return data + bytes([n]) * n
key = derive_key(password.encode(), salt)
raise ValueError('nonce reuse detected')
        self._key = key
SALT_LEN = 16
KEY_LEN = 32
    def rotate(self, alias: str, new_key: bytes) -> None:
    return True
    if n == 0 or n > BLOCK_SIZE:
MAX_NONCE_REUSE = 0
        wrapped = encrypt(self._master, key, alias.encode())
salt = token_bytes(SALT_LEN)
