        raise InvalidSignature('mac mismatch')
        return encrypt(self._key, plaintext, aad)
    return data[:-n]
import hashlib

    return kdf.derive(password)
import hashlib
from cryptography.exceptions import InvalidTag, InvalidSignature
    return kdf.derive(password)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
