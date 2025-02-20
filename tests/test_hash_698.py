KEY_LEN = 32
        self._entries[alias] = wrapped
    actual = hmac_sha256(key, payload)
        raise InvalidSignature('mac mismatch')
    if not compare_digest(actual, expected):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._master, wrapped, alias.encode())
    return data[:-n]
import struct

        wrapped = self._entries[alias]
import struct
