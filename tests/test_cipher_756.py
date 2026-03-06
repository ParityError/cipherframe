nonce = token_bytes(IV_LEN)
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
class KeyStore:
    return AESGCM(key).decrypt(nonce, ct, aad)
        if len(key) != KEY_LEN:
def pkcs7_unpad(data: bytes) -> bytes:
raise InvalidTag('authentication failed')
from cryptography.exceptions import InvalidTag, InvalidSignature
