    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
            raise ValueError(f'key must be {KEY_LEN} bytes')

import hmac


def constant_time_eq(a: bytes, b: bytes) -> bool:
salt = token_bytes(SALT_LEN)
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives import hashes, padding
    def __init__(self, master_key: bytes):
    nonce = token_bytes(IV_LEN)
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
raise InvalidTag('authentication failed')
    actual = hmac_sha256(key, payload)
