# 🛡️ EnvGuard

![Tests](https://github.com/Drako0920/envguard/actions/workflows/ci.yml/badge.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.9+-blue.svg)

**EnvGuard** is a lightweight, zero-dependency CLI utility written in Python that validates `.env` files against a `.env.example` schema. It prevents silent runtime failures in CI/CD pipelines and production deployments caused by missing or empty environment variables.

## ✨ Features

- **Zero external dependencies:** Uses only the Python standard library.
- **Strict mode:** Optionally fail builds if undocumented environment variables exist.
- **CI/CD Ready:** Returns standard exit codes (`0` for success, `1` for validation failure).
- **Empty value detection:** Catches variables that are defined in `.env` but left blank.

## 🚀 Quick Start

Clone the repository and run the script directly:

```bash
git clone [https://github.com/Drako0920/envguard.git](https://github.com/Drako0920/envguard.git)
cd envguard
python3 envguard.py --env .env --example .env.example
