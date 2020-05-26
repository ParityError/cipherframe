class KeyStore:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    nonce = token_bytes(IV_LEN)
        return encrypt(self._key, plaintext, aad)
    return compare_digest(a, b)

        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives import hashes, padding
        raise InvalidSignature('mac mismatch')
        return decrypt(self._master, wrapped, alias.encode())
from secrets import token_bytes, compare_digest
        raise InvalidSignature('mac mismatch')
    actual = hmac_sha256(key, payload)
def fingerprint(public_key: bytes) -> str:
