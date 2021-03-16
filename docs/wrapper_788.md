        raise InvalidSignature('mac mismatch')
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
        raise InvalidSignature('mac mismatch')

import hmac
    return data + bytes([n]) * n

        self.store(alias, new_key)

        return decrypt(self._key, blob, aad)
