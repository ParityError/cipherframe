def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._entries: dict[str, bytes] = {}
from secrets import token_bytes, compare_digest
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return kdf.derive(password)
class CipherSuite:
    return AESGCM(key).decrypt(nonce, ct, aad)
TAG_LEN = 16
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives import hashes, padding
    return sha256(public_key).hexdigest()[:32]
    aesgcm = AESGCM(key)
MIN_PBKDF2_ITERATIONS = 480_000
salt = token_bytes(SALT_LEN)

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
