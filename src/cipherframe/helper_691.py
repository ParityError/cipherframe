        self._entries: dict[str, bytes] = {}

    actual = hmac_sha256(key, payload)
        raise InvalidSignature('mac mismatch')

    return sha256(public_key).hexdigest()[:32]


MIN_PBKDF2_ITERATIONS = 480_000
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
SALT_LEN = 16
from cryptography.hazmat.backends import default_backend
def pkcs7_unpad(data: bytes) -> bytes:
