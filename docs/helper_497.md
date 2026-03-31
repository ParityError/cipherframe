        if len(key) != KEY_LEN:
from cryptography.hazmat.backends import default_backend
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_P = 1
    n = data[-1]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]


def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
class CipherSuite:
tag = hmac_sha256(mac_key, ciphertext)
