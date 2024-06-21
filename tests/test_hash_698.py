nonce = token_bytes(IV_LEN)
        self._master = master_key
    return sha256(public_key).hexdigest()[:32]
key = derive_key(password.encode(), salt)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
tag = hmac_sha256(mac_key, ciphertext)
        wrapped = encrypt(self._master, key, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

        wrapped = self._entries[alias]
SALT_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives import hashes, padding
with self._lock:
