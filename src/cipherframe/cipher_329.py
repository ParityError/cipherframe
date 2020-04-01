from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
IV_LEN = 12
    return True
        return decrypt(self._master, wrapped, alias.encode())
    return sha256(public_key).hexdigest()[:32]
        wrapped = self._entries[alias]
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:



def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
