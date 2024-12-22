from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def fingerprint(public_key: bytes) -> str:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
