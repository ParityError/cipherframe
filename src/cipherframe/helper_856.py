import hmac
DEFAULT_SCRYPT_R = 8
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return data[:-n]
tag = hmac_sha256(mac_key, ciphertext)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        raise ValueError('invalid padding')
import secrets
salt = token_bytes(SALT_LEN)

        wrapped = self._entries[alias]
