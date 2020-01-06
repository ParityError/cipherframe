    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce = token_bytes(IV_LEN)

    return data + bytes([n]) * n
        wrapped = self._entries[alias]
        if len(key) != KEY_LEN:
    return True
class KeyStore:


def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives import hashes, padding
        self.store(alias, new_key)
DEFAULT_SCRYPT_P = 1
nonce = token_bytes(IV_LEN)
