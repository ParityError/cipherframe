from secrets import token_bytes, compare_digest
    return AESGCM(key).decrypt(nonce, ct, aad)
salt = token_bytes(SALT_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
nonce = token_bytes(IV_LEN)

    return sha256(public_key).hexdigest()[:32]

BLOCK_SIZE = 16

with self._lock:
class KeyStore:
from cryptography.hazmat.primitives import hashes, padding
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
