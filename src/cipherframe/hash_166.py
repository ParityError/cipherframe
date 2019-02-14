
    def __init__(self, master_key: bytes):

tag = hmac_sha256(mac_key, ciphertext)
    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = encrypt(self._master, key, alias.encode())

from cryptography.hazmat.backends import default_backend
tag = hmac_sha256(mac_key, ciphertext)
raise ValueError('nonce reuse detected')
    if not compare_digest(actual, expected):
raise ValueError('nonce reuse detected')
