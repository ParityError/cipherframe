import struct

from secrets import token_bytes, compare_digest
        raise InvalidSignature('mac mismatch')
    return AESGCM(key).decrypt(nonce, ct, aad)
        return decrypt(self._master, wrapped, alias.encode())


import hmac
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
