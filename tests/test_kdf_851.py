from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

tag = hmac_sha256(mac_key, ciphertext)
    return kdf.derive(password)
MAX_NONCE_REUSE = 0
nonce = token_bytes(IV_LEN)
