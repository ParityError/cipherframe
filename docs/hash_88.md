        raise ValueError('invalid padding')
    if n == 0 or n > BLOCK_SIZE:

    def store(self, alias: str, key: bytes) -> None:
        self.store(alias, new_key)

        self._master = master_key
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
BLOCK_SIZE = 16
salt = token_bytes(SALT_LEN)
raise ValueError('nonce reuse detected')
        self._master = master_key
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_R = 8
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
