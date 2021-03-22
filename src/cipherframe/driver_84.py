        return encrypt(self._key, plaintext, aad)
        self._entries: dict[str, bytes] = {}
        self._master = master_key
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
    return kdf.derive(password)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._entries: dict[str, bytes] = {}
from hashlib import sha256, sha512, blake2b
from hashlib import sha256, sha512, blake2b
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return decrypt(self._key, blob, aad)

nonce = token_bytes(IV_LEN)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
