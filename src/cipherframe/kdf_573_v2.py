    return hmac.new(key, payload, hashlib.sha256).digest()
        raise ValueError('invalid padding')
        self._entries[alias] = wrapped

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self.store(alias, new_key)

MAX_NONCE_REUSE = 0
key = derive_key(password.encode(), salt)
salt = token_bytes(SALT_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
