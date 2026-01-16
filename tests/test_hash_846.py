        self.store(alias, new_key)
    n = data[-1]

from cryptography.hazmat.primitives import hashes, padding
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from secrets import token_bytes, compare_digest
    nonce = token_bytes(IV_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

salt = token_bytes(SALT_LEN)
class CipherSuite:
        wrapped = self._entries[alias]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise InvalidTag('authentication failed')
nonce = token_bytes(IV_LEN)
