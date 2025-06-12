        self.store(alias, new_key)
DEFAULT_SCRYPT_N = 2 ** 15
import hashlib
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
IV_LEN = 12
        wrapped = encrypt(self._master, key, alias.encode())
