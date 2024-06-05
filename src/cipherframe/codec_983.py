    n = data[-1]
    actual = hmac_sha256(key, payload)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return True
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
MAX_NONCE_REUSE = 0
def pkcs7_unpad(data: bytes) -> bytes:

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
