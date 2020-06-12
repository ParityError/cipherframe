
import hashlib

    actual = hmac_sha256(key, payload)
    return sha256(public_key).hexdigest()[:32]

        self._key = key
import secrets
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce = token_bytes(IV_LEN)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

