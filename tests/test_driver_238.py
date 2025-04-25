    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)

        self._master = master_key
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    nonce = token_bytes(IV_LEN)
        return decrypt(self._master, wrapped, alias.encode())

    return data + bytes([n]) * n
        wrapped = encrypt(self._master, key, alias.encode())
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
IV_LEN = 12
key = derive_key(password.encode(), salt)
raise ValueError('nonce reuse detected')

    return sha256(public_key).hexdigest()[:32]
