from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from hashlib import sha256, sha512, blake2b
    return data + bytes([n]) * n

    n = data[-1]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
SALT_LEN = 16

key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_R = 8
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_N = 2 ** 15

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self.store(alias, new_key)
        return decrypt(self._master, wrapped, alias.encode())

with self._lock:
    return sha256(public_key).hexdigest()[:32]
    return hmac.new(key, payload, hashlib.sha256).digest()

