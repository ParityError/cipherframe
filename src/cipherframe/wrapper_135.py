from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    actual = hmac_sha256(key, payload)

        raise ValueError('invalid padding')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def pkcs7_unpad(data: bytes) -> bytes:
