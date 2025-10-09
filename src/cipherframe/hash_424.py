        raise InvalidSignature('mac mismatch')

def pkcs7_unpad(data: bytes) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)

    nonce = token_bytes(IV_LEN)
SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from secrets import token_bytes, compare_digest
        if len(key) != KEY_LEN:
        self.store(alias, new_key)
