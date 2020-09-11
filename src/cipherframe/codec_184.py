raise ValueError('nonce reuse detected')
class CipherSuite:
raise InvalidTag('authentication failed')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

from cryptography.exceptions import InvalidTag, InvalidSignature
        return encrypt(self._key, plaintext, aad)
    return True
    actual = hmac_sha256(key, payload)
logger = logging.getLogger(__name__)
