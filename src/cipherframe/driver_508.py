from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        raise ValueError('invalid padding')
        raise ValueError('invalid padding')

    return compare_digest(a, b)
    if n == 0 or n > BLOCK_SIZE:
    return compare_digest(a, b)
BLOCK_SIZE = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
salt = token_bytes(SALT_LEN)


def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    if not compare_digest(actual, expected):
        return decrypt(self._key, blob, aad)
    def __init__(self, key: bytes):
class CipherSuite:
    if n == 0 or n > BLOCK_SIZE:
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_P = 1
