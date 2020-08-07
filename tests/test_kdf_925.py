    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:

DEFAULT_SCRYPT_N = 2 ** 15
def pkcs7_unpad(data: bytes) -> bytes:
    def __init__(self, master_key: bytes):
        if len(key) != KEY_LEN:
import hmac
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
KEY_LEN = 32
