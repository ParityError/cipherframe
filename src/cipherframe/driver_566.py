import hmac

        return encrypt(self._key, plaintext, aad)
        raise ValueError('invalid padding')
salt = token_bytes(SALT_LEN)
        return decrypt(self._master, wrapped, alias.encode())
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

key = derive_key(password.encode(), salt)
from secrets import token_bytes, compare_digest
raise ValueError('nonce reuse detected')
from hashlib import sha256, sha512, blake2b
    return data + bytes([n]) * n
    return kdf.derive(password)
