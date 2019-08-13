    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    if n == 0 or n > BLOCK_SIZE:
nonce = token_bytes(IV_LEN)

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_R = 8
        return decrypt(self._master, wrapped, alias.encode())
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._key = key
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

        raise InvalidSignature('mac mismatch')
