# Python Cipher Lab

Ten small Python programs covering the core ideas of a data privacy practical: classical ciphers, frequency analysis, stream and block ciphers, and random number generation.

Each script is self-contained, uses only the Python standard library, and prompts for its input. Most of the ciphers encrypt your message and then decrypt it again, so you can check the round trip.

> **For learning only.** Do not use this code to protect real data. The DES and AES scripts are simplified teaching models, not the real algorithms. See [Limitations](#limitations).

## What's inside

### Classical ciphers

| Script | Topic | What it does |
| --- | --- | --- |
| [`Caser_Cipher.py`](Caser_Cipher.py) | Caesar cipher | Shifts each letter by a fixed amount. Enter a negative shift to decrypt. |
| [`SubstitutionCipher.py`](SubstitutionCipher.py) | Simple substitution | Replaces each letter using a 26-letter key alphabet |
| [`VignereCipher.py`](VignereCipher.py) | Vigenère cipher | Shifts letters using a repeating keyword |
| [`VenumCipher.py`](VenumCipher.py) | Autokey cipher | Like Vigenère, but the message itself extends the key |

### Cryptanalysis

| Script | Topic | What it does |
| --- | --- | --- |
| [`FrequecyAnalysis.py`](FrequecyAnalysis.py) | Frequency analysis | Counts and ranks the letters in a ciphertext |

### Modern symmetric ciphers

| Script | Topic | What it does |
| --- | --- | --- |
| [`RC4.PY`](RC4.PY) | RC4 stream cipher | Full implementation: key scheduling (KSA) and keystream generation (PRGA) |
| [`DES.PY`](DES.PY) | DES (simplified) | One Feistel round on a 64-bit block, with XOR as the round function |
| [`AES.PY`](AES.PY) | AES (simplified) | Only the AddRoundKey (XOR) step, on a 128-bit block |

### Random number generation

| Script | Topic | What it does |
| --- | --- | --- |
| [`LinearCongruentialgen.PY`](LinearCongruentialgen.PY) | Linear congruential generator | Generates `X(n+1) = (a * X(n) + c) mod m` |
| [`Ansirng.py`](Ansirng.py) | Secure random bytes | Uses Python's `secrets` module to get random bytes from the operating system |

## Getting started

You need Python 3.6 or later. There is nothing else to install.

```bash
git clone https://github.com/Durgesh-Potukuchi/DataPrivacyCodes.git python-cipher-lab
cd python-cipher-lab
python VignereCipher.py
```

On some systems the command is `python3` instead of `python`.

## Examples

**Vigenère cipher**

```text
Enter the message: Attack at Dawn
Enter the Vigenère key word: LEMON

Encrypted Text: Lxfopv ef Rnhr
Decrypted Text: Attack at Dawn
```

**RC4**

```text
Enter the message: Plaintext
Enter the key (string): Key

Encrypted Data (Hex): bbf316e8d940af0ad3
Decrypted Data: Plaintext
```

**Linear congruential generator**

```text
Enter the seed value (X0): 7
Enter the multiplier (a): 5
Enter the increment (c): 3
Enter the modulus (m): 16
How many numbers to generate: 10

Generated sequence:
[6, 1, 8, 11, 10, 5, 12, 15, 14, 9]
```

## Try it: break a Caesar cipher

1. Run `Caser_Cipher.py` on a long English paragraph with a shift of your choice.
2. Paste the result into `FrequecyAnalysis.py`.
3. The most common letter probably stands for `E`. The distance between the two is the shift.
4. Run `Caser_Cipher.py` again with the negative of that shift to recover the message.

This works because a Caesar cipher changes the letters but keeps their frequencies. Short messages may not have enough letters for it to work.

## Limitations

- **DES** runs one round instead of 16 and leaves out the initial and final permutations, expansion, S-boxes and key schedule. Half of the plaintext block appears unchanged in the output, and only the first 4 key characters are used.
- **AES** leaves out SubBytes, ShiftRows, MixColumns and key expansion. It reuses the same key in every round, so the result is the same as a single XOR with the key.
- **Block size:** DES handles one block of up to 8 characters and AES one block of up to 16. Longer input is cut off. Shorter input is padded with null characters, which stay in the decrypted text.
- **Key length:** DES needs a key of at least 4 characters and AES needs 16. Shorter keys cause an error.
- **Characters:** the classical ciphers, DES and AES expect plain English (ASCII) text.
- **RC4** is implemented in full, but the algorithm itself is broken and should not be used in new systems.
- **LCG** output is predictable and must never be used for keys or passwords.
- **`Ansirng.py`** is a wrapper around `secrets`, not an implementation of an ANSI generator such as X9.17.

## Author

**Durgesh Potukuchi** · [GitHub](https://github.com/Durgesh-Potukuchi)
