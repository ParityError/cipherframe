        raise ValueError('invalid padding')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self.store(alias, new_key)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return data + bytes([n]) * n

            raise ValueError(f'key must be {KEY_LEN} bytes')
from hashlib import sha256, sha512, blake2b
    aesgcm = AESGCM(key)
raise ValueError('nonce reuse detected')
    return kdf.derive(password)
def pkcs7_unpad(data: bytes) -> bytes:
