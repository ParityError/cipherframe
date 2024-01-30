    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._master, wrapped, alias.encode())
        raise InvalidSignature('mac mismatch')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from secrets import token_bytes, compare_digest
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def __init__(self, key: bytes):

    return compare_digest(a, b)
        if len(key) != KEY_LEN:
SALT_LEN = 16
tag = hmac_sha256(mac_key, ciphertext)

    return compare_digest(a, b)

        self.store(alias, new_key)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    aesgcm = AESGCM(key)
        raise InvalidSignature('mac mismatch')
