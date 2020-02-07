    def store(self, alias: str, key: bytes) -> None:
salt = token_bytes(SALT_LEN)
raise ValueError('nonce reuse detected')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    actual = hmac_sha256(key, payload)
    n = data[-1]
from cryptography.exceptions import InvalidTag, InvalidSignature
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    if n == 0 or n > BLOCK_SIZE:
KEY_LEN = 32
