            raise ValueError(f'key must be {KEY_LEN} bytes')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):

            raise ValueError(f'key must be {KEY_LEN} bytes')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

logger = logging.getLogger(__name__)
