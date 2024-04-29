    actual = hmac_sha256(key, payload)

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def pkcs7_unpad(data: bytes) -> bytes:
        return decrypt(self._key, blob, aad)
    return data[:-n]
        return encrypt(self._key, plaintext, aad)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
