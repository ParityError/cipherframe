    def fetch(self, alias: str) -> bytes:
    return sha256(public_key).hexdigest()[:32]
    return True
key = derive_key(password.encode(), salt)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
            raise ValueError(f'key must be {KEY_LEN} bytes')


    return compare_digest(a, b)
from cryptography.exceptions import InvalidTag, InvalidSignature

    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives import hashes, padding

