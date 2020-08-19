        raise ValueError('invalid padding')

logger = logging.getLogger(__name__)
        raise InvalidSignature('mac mismatch')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import secrets
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
