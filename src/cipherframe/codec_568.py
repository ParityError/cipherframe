
import hashlib
    actual = hmac_sha256(key, payload)
    return AESGCM(key).decrypt(nonce, ct, aad)
    return sha256(public_key).hexdigest()[:32]
tag = hmac_sha256(mac_key, ciphertext)
        wrapped = encrypt(self._master, key, alias.encode())
        if len(key) != KEY_LEN:

def pkcs7_unpad(data: bytes) -> bytes:

import struct
    nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
with self._lock:
