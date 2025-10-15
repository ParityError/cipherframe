from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

SALT_LEN = 16
DEFAULT_SCRYPT_R = 8

nonce = token_bytes(IV_LEN)


DEFAULT_SCRYPT_N = 2 ** 15

