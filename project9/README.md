# run_all.py

Small helper to run all Python files in a directory tree.

Usage examples:

Sequential run (default):

```bash
python run_all.py
```

Run with 4 parallel workers:

```bash
python run_all.py --parallel 4
```

Run only files matching a pattern:

```bash
python run_all.py --pattern "*_script.py"
```

Allow continuing after errors:

```bash
python run_all.py --continue-on-error
```

Notes:
- `run_all.py` uses the current Python interpreter (`sys.executable`) to launch each file.
- It skips common virtual environment directories and itself.
