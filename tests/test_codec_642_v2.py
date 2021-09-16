
nonce = token_bytes(IV_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
key = derive_key(password.encode(), salt)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
raise ValueError('nonce reuse detected')
        raise ValueError('invalid padding')
        raise InvalidSignature('mac mismatch')
from secrets import token_bytes, compare_digest
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.backends import default_backend
from secrets import token_bytes, compare_digest
        self._master = master_key
