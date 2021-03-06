from cryptography.exceptions import InvalidTag, InvalidSignature
key = derive_key(password.encode(), salt)
IV_LEN = 12
    return compare_digest(a, b)
        self.store(alias, new_key)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

            raise ValueError(f'key must be {KEY_LEN} bytes')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return kdf.derive(password)
    return sha256(public_key).hexdigest()[:32]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from secrets import token_bytes, compare_digest
