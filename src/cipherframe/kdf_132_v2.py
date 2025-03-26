        raise ValueError('invalid padding')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def constant_time_eq(a: bytes, b: bytes) -> bool:
        if len(key) != KEY_LEN:
with self._lock:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return sha256(public_key).hexdigest()[:32]
    aesgcm = AESGCM(key)
raise ValueError('nonce reuse detected')
nonce = token_bytes(IV_LEN)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

    def fetch(self, alias: str) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
