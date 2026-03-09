#!/usr/bin/env python3
"""Validate catalog entries against the JSON schema.

Usage:
    python prototype-catalog/scripts/validate_catalog.py

Validates all YAML files in prototype-catalog/catalog/ against the
catalog-entry.schema.json schema. Exits with code 1 if any entry is invalid.
"""

import json
import sys
from pathlib import Path

try:
    import jsonschema
except ImportError:
    print("jsonschema package is required. Install with: pip install jsonschema")
    sys.exit(1)

try:
    import yaml
except ImportError:
    print("pyyaml package is required. Install with: pip install pyyaml")
    sys.exit(1)


def load_schema():
    """Load the catalog entry JSON schema."""
    schema_path = Path(__file__).parent.parent / "schemas" / "catalog-entry.schema.json"
    with open(schema_path) as f:
        return json.load(f)


def validate_entry(entry_path, schema):
    """Validate a single catalog entry against the schema.

    Returns a list of validation error messages (empty if valid).
    """
    errors = []
    try:
        with open(entry_path) as f:
            entry = yaml.safe_load(f)
    except yaml.YAMLError as e:
        return [f"YAML parse error: {e}"]

    validator = jsonschema.Draft7Validator(schema)
    for error in validator.iter_errors(entry):
        path = " -> ".join(str(p) for p in error.absolute_path) if error.absolute_path else "(root)"
        errors.append(f"  {path}: {error.message}")

    return errors


def main():
    """Validate all catalog entries."""
    catalog_dir = Path(__file__).parent.parent / "catalog"
    schema = load_schema()

    yaml_files = sorted(catalog_dir.glob("*.yaml")) + sorted(catalog_dir.glob("*.yml"))

    if not yaml_files:
        print("No catalog entries found.")
        return 0

    total_errors = 0
    for entry_path in yaml_files:
        errors = validate_entry(entry_path, schema)
        if errors:
            print(f"INVALID: {entry_path.name}")
            for error in errors:
                print(error)
            total_errors += len(errors)
        else:
            print(f"  VALID: {entry_path.name}")

    print(f"\n{len(yaml_files)} entries checked, {total_errors} errors found.")
    return 1 if total_errors > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
