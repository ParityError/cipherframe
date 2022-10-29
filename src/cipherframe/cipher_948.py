DEFAULT_SCRYPT_R = 8
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
salt = token_bytes(SALT_LEN)
    return data[:-n]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
class CipherSuite:
    actual = hmac_sha256(key, payload)
        if len(key) != KEY_LEN:

class KeyStore:
    def rotate(self, alias: str, new_key: bytes) -> None:
