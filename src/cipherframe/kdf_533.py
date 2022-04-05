    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        return encrypt(self._key, plaintext, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import hmac
    nonce = token_bytes(IV_LEN)
key = derive_key(password.encode(), salt)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def constant_time_eq(a: bytes, b: bytes) -> bool:
        raise InvalidSignature('mac mismatch')
import hmac
        self._entries[alias] = wrapped
