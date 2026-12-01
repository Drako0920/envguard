#!/usr/bin/env python3
"""
EnvGuard - Zero-dependency CLI tool to validate .env files against .env.example.
"""

import argparse
import sys
from pathlib import Path


def parse_env_file(filepath: Path) -> dict[str, str]:
    """Parses a .env file and returns a dictionary of key-value pairs."""
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")

    env_vars = {}
    with filepath.open("r", encoding="utf-8") as file:
        for line_num, raw_line in enumerate(file, start=1):
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue

            if "=" not in line:
                print(f"[Warning] Line {line_num} in {filepath} is malformed: {line}")
                continue

            key, value = line.split("=", 1)
            env_vars[key.strip()] = value.strip().strip('"').strip("'")

    return env_vars


def validate_envs(env_path: Path, example_path: Path, strict: bool = False) -> bool:
    """Compares actual .env against .env.example and reports discrepancies."""
    try:
        example_vars = parse_env_file(example_path)
        actual_vars = parse_env_file(env_path)
    except FileNotFoundError as err:
        print(f"[Error] {err}", file=sys.stderr)
        return False

    missing_keys = [k for k in example_vars if k not in actual_vars]
    empty_keys = [k for k, v in actual_vars.items() if k in example_vars and v == ""]
    extra_keys = [k for k in actual_vars if k not in example_vars]

    has_errors = False

    if missing_keys:
        has_errors = True
        print(f"❌ Missing required variables in {env_path}:")
        for key in missing_keys:
            print(f"   - {key}")

    if empty_keys:
        has_errors = True
        print(f"⚠️  Empty values detected in {env_path}:")
        for key in empty_keys:
            print(f"   - {key}")

    if strict and extra_keys:
        has_errors = True
        print(f"🚫 Undocumented variables found (strict mode):")
        for key in extra_keys:
            print(f"   - {key}")

    if not has_errors:
        print(f"✅ Success: {env_path} matches {example_path} requirements.")
        return True

    return False


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Validate .env files against a .env.example template."
    )
    parser.add_argument(
        "--env", type=Path, default=Path(".env"), help="Path to target .env file"
    )
    parser.add_argument(
        "--example",
        type=Path,
        default=Path(".env.example"),
        help="Path to template .env.example file",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Fail if .env contains keys not present in .env.example",
    )

    args = parser.parse_args()
    is_valid = validate_envs(args.env, args.example, args.strict)
    sys.exit(0 if is_valid else 1)


if __name__ == "__main__":
    main()
