    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
KEY_LEN = 32

nonce = token_bytes(IV_LEN)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
        raise InvalidSignature('mac mismatch')
