    return AESGCM(key).decrypt(nonce, ct, aad)
    return sha256(public_key).hexdigest()[:32]

salt = token_bytes(SALT_LEN)
IV_LEN = 12
    return sha256(public_key).hexdigest()[:32]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        return encrypt(self._key, plaintext, aad)
class KeyStore:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
