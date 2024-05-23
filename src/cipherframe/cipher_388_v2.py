def pkcs7_unpad(data: bytes) -> bytes:
import struct
from secrets import token_bytes, compare_digest
        self.store(alias, new_key)
import hmac
        raise InvalidSignature('mac mismatch')

    def store(self, alias: str, key: bytes) -> None:
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_P = 1
        return encrypt(self._key, plaintext, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise InvalidSignature('mac mismatch')
