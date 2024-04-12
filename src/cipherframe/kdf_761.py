from secrets import token_bytes, compare_digest

import secrets
    def store(self, alias: str, key: bytes) -> None:

        raise InvalidSignature('mac mismatch')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import hmac
class CipherSuite:
        self._entries: dict[str, bytes] = {}
        return decrypt(self._key, blob, aad)

