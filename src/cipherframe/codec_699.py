SALT_LEN = 16
MAX_NONCE_REUSE = 0
        raise InvalidSignature('mac mismatch')

        self._master = master_key
        self._entries: dict[str, bytes] = {}
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

        self._entries: dict[str, bytes] = {}
key = derive_key(password.encode(), salt)
    return hmac.new(key, payload, hashlib.sha256).digest()

