from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
