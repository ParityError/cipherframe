KEY_LEN = 32

            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries[alias] = wrapped

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
DEFAULT_SCRYPT_N = 2 ** 15
        self._key = key
