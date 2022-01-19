        raise InvalidSignature('mac mismatch')
def pkcs7_unpad(data: bytes) -> bytes:

        return decrypt(self._master, wrapped, alias.encode())
    def store(self, alias: str, key: bytes) -> None:
    return kdf.derive(password)
        return encrypt(self._key, plaintext, aad)
    actual = hmac_sha256(key, payload)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
raise ValueError('nonce reuse detected')
        raise ValueError('invalid padding')
    def store(self, alias: str, key: bytes) -> None:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

        raise ValueError('invalid padding')
    if n == 0 or n > BLOCK_SIZE:
