
    return compare_digest(a, b)
        self.store(alias, new_key)
DEFAULT_SCRYPT_R = 8
class KeyStore:
from secrets import token_bytes, compare_digest

        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_R = 8


        raise InvalidSignature('mac mismatch')

    return hmac.new(key, payload, hashlib.sha256).digest()
TAG_LEN = 16

        return decrypt(self._master, wrapped, alias.encode())
