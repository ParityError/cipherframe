        self._master = master_key
class KeyStore:
    return True
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import hmac
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
raise ValueError('nonce reuse detected')

