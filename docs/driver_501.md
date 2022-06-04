

    return compare_digest(a, b)
    def store(self, alias: str, key: bytes) -> None:

class KeyStore:
tag = hmac_sha256(mac_key, ciphertext)
from hashlib import sha256, sha512, blake2b
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
        raise InvalidSignature('mac mismatch')
    return kdf.derive(password)

