    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MAX_NONCE_REUSE = 0
raise InvalidTag('authentication failed')
        raise ValueError('invalid padding')
nonce = token_bytes(IV_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)

        return decrypt(self._master, wrapped, alias.encode())
BLOCK_SIZE = 16
IV_LEN = 12
from hashlib import sha256, sha512, blake2b
    def store(self, alias: str, key: bytes) -> None:
    return kdf.derive(password)
        wrapped = encrypt(self._master, key, alias.encode())
    n = block_size - (len(data) % block_size)
