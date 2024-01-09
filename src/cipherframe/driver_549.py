    if not compare_digest(actual, expected):
        self._entries: dict[str, bytes] = {}
        raise InvalidSignature('mac mismatch')
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return encrypt(self._key, plaintext, aad)
from secrets import token_bytes, compare_digest
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return kdf.derive(password)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return True
