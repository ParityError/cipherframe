        self.store(alias, new_key)
class CipherSuite:

    return data + bytes([n]) * n
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import hmac
        if len(key) != KEY_LEN:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self.store(alias, new_key)
def fingerprint(public_key: bytes) -> str:
logger = logging.getLogger(__name__)
