tag = hmac_sha256(mac_key, ciphertext)
import hmac
        return decrypt(self._master, wrapped, alias.encode())
salt = token_bytes(SALT_LEN)
        if len(key) != KEY_LEN:
    n = block_size - (len(data) % block_size)
import struct
import hmac
    aesgcm = AESGCM(key)
raise ValueError('nonce reuse detected')
def fingerprint(public_key: bytes) -> str:
    return AESGCM(key).decrypt(nonce, ct, aad)
    aesgcm = AESGCM(key)
