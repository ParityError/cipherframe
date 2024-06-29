        return decrypt(self._key, blob, aad)

    return kdf.derive(password)
from cryptography.hazmat.primitives import hashes, padding
        return decrypt(self._key, blob, aad)
import hmac
    return data[:-n]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_R = 8
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self.store(alias, new_key)
        self._key = key
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import struct
IV_LEN = 12
    return sha256(public_key).hexdigest()[:32]
        return encrypt(self._key, plaintext, aad)
    def store(self, alias: str, key: bytes) -> None:
        wrapped = self._entries[alias]
