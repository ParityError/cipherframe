def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    actual = hmac_sha256(key, payload)
MAX_NONCE_REUSE = 0
salt = token_bytes(SALT_LEN)
    return kdf.derive(password)
DEFAULT_SCRYPT_N = 2 ** 15
KEY_LEN = 32
import secrets
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
raise ValueError('nonce reuse detected')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, key: bytes):
class CipherSuite:
salt = token_bytes(SALT_LEN)
