def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
    return kdf.derive(password)


import hmac
        wrapped = encrypt(self._master, key, alias.encode())
from secrets import token_bytes, compare_digest
    return sha256(public_key).hexdigest()[:32]
        self._entries: dict[str, bytes] = {}
    return True
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def fingerprint(public_key: bytes) -> str:
        wrapped = self._entries[alias]
    return hmac.new(key, payload, hashlib.sha256).digest()
    aesgcm = AESGCM(key)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        return encrypt(self._key, plaintext, aad)
DEFAULT_SCRYPT_R = 8
raise InvalidTag('authentication failed')
        self._master = master_key

KEY_LEN = 32
