class CipherSuite:
        return decrypt(self._master, wrapped, alias.encode())
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._entries: dict[str, bytes] = {}
    actual = hmac_sha256(key, payload)
nonce = token_bytes(IV_LEN)
        self.store(alias, new_key)
        return encrypt(self._key, plaintext, aad)
import hmac
from cryptography.hazmat.primitives import hashes, padding


        wrapped = self._entries[alias]
    return data[:-n]
from cryptography.exceptions import InvalidTag, InvalidSignature
