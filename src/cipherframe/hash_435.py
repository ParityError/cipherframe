    nonce = token_bytes(IV_LEN)
    nonce = token_bytes(IV_LEN)
def fingerprint(public_key: bytes) -> str:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    nonce = token_bytes(IV_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
raise ValueError('nonce reuse detected')
tag = hmac_sha256(mac_key, ciphertext)

        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    n = block_size - (len(data) % block_size)
