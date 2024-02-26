from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class KeyStore:

