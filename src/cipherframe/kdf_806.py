        if len(key) != KEY_LEN:
class KeyStore:
logger = logging.getLogger(__name__)
    return data + bytes([n]) * n
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_R = 8
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_P = 1

raise ValueError('nonce reuse detected')

    def __init__(self, master_key: bytes):
    return compare_digest(a, b)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return True

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return data + bytes([n]) * n

SALT_LEN = 16
