# 🔐 CryptoHack Solutions  (Madhan.M)(27thEncoder)

![Python](https://www.python.org/)

Pure Python solve scripts for [CryptoHack](https://cryptohack.org) challenges—implemented from scratch without relying on `pwntools` or external solver shortcuts.
Made Just Because CryptoHack removed the restriction on writeups in late 2026......

> **Note:** Hardcoded `crypto{...}` flags are omitted from all scripts. Execute any `.py` file locally to output the flag.

---

## 📊 Track Progress

| # | Track | Status | Completed | Directory |
| :--- | :--- | :---: | :---: | :--- |
| **01** | Introduction to CryptoHack | ✅ Completed | `10 / 10` | [`01-introduction/`](./01-introduction) |
| **02** | General | 🔄 Up Next | `0 / 18` | `02-general/` |
| **03** | Mathematics | ⬜ Pending | `0 / 18` | `03-mathematics/` |
| **04** | Symmetric Ciphers | ⬜ Pending | `0 / 28` | `04-symmetric-ciphers/` |
| **05** | Public-Key Cryptography | ⬜ Pending | `0 / 32` | `05-public-key/` |

---

## 🗂️ Challenge Index

### `01-introduction/` (i felt challenges from 7 to 10 are the best one,s to share.....


| # | Challenge Name | Script | 
| :---: | :--- | :--- |
| 07 | XOR Starter | [`07_xor_starter.py`](./01-introduction/07_xor_starter.py) |
| 08 | XOR Properties | [`08_xor_properties.py`](./01-introduction/08_xor_properties.py) |
| 09 | Favourite Byte | [`09_favourite_byte.py`](./01-introduction/09_favourite_byte.py) |
| 10 | You either know, XOR you don't | [`10_you_either_know_xor_you_dont.py`](./01-introduction/10_you_either_know_xor_you_dont.py) |

---

## ⚙️ Local Execution

```bash
git clone https://github.com/27thEncoder/CryptoHack-Writeup-27thEncoder/
cd CryptoHack-Writeup-27thEncoder

# Run any solver directly
python3 01-introduction/10_you_either_know_xor_you_dont.py
```

### Dependencies
* **Introduction & General:** Standard Python 3 (`sys`, `base64`)
* **Upcoming Tracks (Math / AES / RSA):** `pycryptodome` (`pip install pycryptodome`)
