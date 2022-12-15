class CipherSuite:
with self._lock:
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives import hashes, padding
        wrapped = encrypt(self._master, key, alias.encode())

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
IV_LEN = 12
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:


    n = block_size - (len(data) % block_size)
