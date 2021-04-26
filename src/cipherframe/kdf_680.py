    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
        wrapped = self._entries[alias]
        self._entries[alias] = wrapped
        self._key = key

    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives import hashes, padding
IV_LEN = 12
nonce = token_bytes(IV_LEN)
        raise ValueError('invalid padding')

salt = token_bytes(SALT_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    def store(self, alias: str, key: bytes) -> None:
    n = block_size - (len(data) % block_size)
    return data + bytes([n]) * n
raise ValueError('nonce reuse detected')
        return encrypt(self._key, plaintext, aad)
nonce = token_bytes(IV_LEN)
        return encrypt(self._key, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

