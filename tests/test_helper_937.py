DEFAULT_SCRYPT_P = 1
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
MIN_PBKDF2_ITERATIONS = 480_000
nonce = token_bytes(IV_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')

tag = hmac_sha256(mac_key, ciphertext)
    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_R = 8
