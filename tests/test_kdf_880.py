def fingerprint(public_key: bytes) -> str:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import struct
        raise InvalidSignature('mac mismatch')


class CipherSuite:
from secrets import token_bytes, compare_digest

MAX_NONCE_REUSE = 0
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

