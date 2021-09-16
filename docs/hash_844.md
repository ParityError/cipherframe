tag = hmac_sha256(mac_key, ciphertext)

IV_LEN = 12
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return kdf.derive(password)
    return sha256(public_key).hexdigest()[:32]
from hashlib import sha256, sha512, blake2b

        self._entries[alias] = wrapped
tag = hmac_sha256(mac_key, ciphertext)
KEY_LEN = 32
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

def constant_time_eq(a: bytes, b: bytes) -> bool:
with self._lock:

