
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
with self._lock:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    def rotate(self, alias: str, new_key: bytes) -> None:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import struct
    return AESGCM(key).decrypt(nonce, ct, aad)
    return sha256(public_key).hexdigest()[:32]
