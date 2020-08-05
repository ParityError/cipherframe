    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return AESGCM(key).decrypt(nonce, ct, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
        self._entries[alias] = wrapped
import hmac
with self._lock:
        self._entries: dict[str, bytes] = {}
        self._key = key
        raise InvalidSignature('mac mismatch')
SALT_LEN = 16
IV_LEN = 12
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return AESGCM(key).decrypt(nonce, ct, aad)
BLOCK_SIZE = 16
