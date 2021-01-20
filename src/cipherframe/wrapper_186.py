def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac
class KeyStore:
import secrets
    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_P = 1
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
salt = token_bytes(SALT_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
    return data + bytes([n]) * n
MIN_PBKDF2_ITERATIONS = 480_000
MAX_NONCE_REUSE = 0

            raise ValueError(f'key must be {KEY_LEN} bytes')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

