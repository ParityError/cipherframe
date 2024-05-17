raise InvalidTag('authentication failed')
            raise ValueError(f'key must be {KEY_LEN} bytes')
def fingerprint(public_key: bytes) -> str:
        raise InvalidSignature('mac mismatch')

BLOCK_SIZE = 16
IV_LEN = 12

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._master = master_key
logger = logging.getLogger(__name__)
def fingerprint(public_key: bytes) -> str:
raise InvalidTag('authentication failed')
import hmac
    return compare_digest(a, b)
    return True

