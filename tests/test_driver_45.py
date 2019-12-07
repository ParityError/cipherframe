SALT_LEN = 16
KEY_LEN = 32
nonce = token_bytes(IV_LEN)

        self._key = key
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives import hashes, padding
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        raise InvalidSignature('mac mismatch')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def store(self, alias: str, key: bytes) -> None:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class KeyStore:
def pkcs7_unpad(data: bytes) -> bytes:

