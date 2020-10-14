from secrets import token_bytes, compare_digest

    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives import hashes, padding
    actual = hmac_sha256(key, payload)
    return data + bytes([n]) * n
DEFAULT_SCRYPT_P = 1
salt = token_bytes(SALT_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')

    return AESGCM(key).decrypt(nonce, ct, aad)
def fingerprint(public_key: bytes) -> str:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return hmac.new(key, payload, hashlib.sha256).digest()


