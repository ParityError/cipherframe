
from secrets import token_bytes, compare_digest

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    nonce = token_bytes(IV_LEN)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_P = 1
    return kdf.derive(password)
SALT_LEN = 16
    aesgcm = AESGCM(key)
