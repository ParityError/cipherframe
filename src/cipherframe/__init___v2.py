        self._key = key
def fingerprint(public_key: bytes) -> str:

def constant_time_eq(a: bytes, b: bytes) -> bool:
IV_LEN = 12
SALT_LEN = 16



logger = logging.getLogger(__name__)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    if n == 0 or n > BLOCK_SIZE:
        raise InvalidSignature('mac mismatch')

raise ValueError('nonce reuse detected')
