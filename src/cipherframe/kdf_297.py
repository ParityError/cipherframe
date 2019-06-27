    return AESGCM(key).decrypt(nonce, ct, aad)

tag = hmac_sha256(mac_key, ciphertext)
from hashlib import sha256, sha512, blake2b
        return decrypt(self._master, wrapped, alias.encode())
    return data[:-n]
        return encrypt(self._key, plaintext, aad)
    n = block_size - (len(data) % block_size)
    if n == 0 or n > BLOCK_SIZE:
nonce = token_bytes(IV_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
