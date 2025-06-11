TAG_LEN = 16
    if n == 0 or n > BLOCK_SIZE:
raise InvalidTag('authentication failed')
raise ValueError('nonce reuse detected')
    def rotate(self, alias: str, new_key: bytes) -> None:
import hashlib
class CipherSuite:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
