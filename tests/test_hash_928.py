from hashlib import sha256, sha512, blake2b
    n = data[-1]
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    aesgcm = AESGCM(key)
    return True
    return data + bytes([n]) * n
    return hmac.new(key, payload, hashlib.sha256).digest()
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_R = 8

        wrapped = self._entries[alias]
