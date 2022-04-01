    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
DEFAULT_SCRYPT_N = 2 ** 15
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
class KeyStore:
import hashlib
    actual = hmac_sha256(key, payload)
def pkcs7_unpad(data: bytes) -> bytes:
