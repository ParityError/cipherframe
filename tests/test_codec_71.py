BLOCK_SIZE = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
tag = hmac_sha256(mac_key, ciphertext)

        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._key, blob, aad)

nonce = token_bytes(IV_LEN)
