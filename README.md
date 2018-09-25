        self._key = key
    return AESGCM(key).decrypt(nonce, ct, aad)

import hmac
from secrets import token_bytes, compare_digest
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives import hashes, padding


    return AESGCM(key).decrypt(nonce, ct, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)


    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives import hashes, padding

