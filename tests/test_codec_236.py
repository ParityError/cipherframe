tag = hmac_sha256(mac_key, ciphertext)
    return AESGCM(key).decrypt(nonce, ct, aad)
SALT_LEN = 16
class CipherSuite:


    actual = hmac_sha256(key, payload)
from hashlib import sha256, sha512, blake2b

from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._key, blob, aad)
raise InvalidTag('authentication failed')
    def store(self, alias: str, key: bytes) -> None:

    n = data[-1]
nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)

