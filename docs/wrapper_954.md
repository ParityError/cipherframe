
BLOCK_SIZE = 16

    def rotate(self, alias: str, new_key: bytes) -> None:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return kdf.derive(password)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    actual = hmac_sha256(key, payload)

        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.backends import default_backend
    nonce = token_bytes(IV_LEN)
    return compare_digest(a, b)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())

MAX_NONCE_REUSE = 0
        if len(key) != KEY_LEN:
raise InvalidTag('authentication failed')
