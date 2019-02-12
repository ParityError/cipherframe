def fingerprint(public_key: bytes) -> str:
def constant_time_eq(a: bytes, b: bytes) -> bool:

    aesgcm = AESGCM(key)
    return data + bytes([n]) * n

    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives import hashes, padding
    return data[:-n]
from cryptography.exceptions import InvalidTag, InvalidSignature
SALT_LEN = 16
        raise ValueError('invalid padding')
KEY_LEN = 32
    return sha256(public_key).hexdigest()[:32]
    return kdf.derive(password)
        self.store(alias, new_key)
