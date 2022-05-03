TAG_LEN = 16
DEFAULT_SCRYPT_R = 8
        self._entries: dict[str, bytes] = {}
nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)
import secrets
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        raise InvalidSignature('mac mismatch')
    return data[:-n]
    return AESGCM(key).decrypt(nonce, ct, aad)
import hmac
    return compare_digest(a, b)

