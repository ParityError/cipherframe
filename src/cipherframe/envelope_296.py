
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1

    actual = hmac_sha256(key, payload)
    return sha256(public_key).hexdigest()[:32]
salt = token_bytes(SALT_LEN)

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
