# Test results

Local run, 2026-12-16:

```bash
mkdir -p /tmp/todo-alibi-test
python3 ~/workspace/makefun-todo-alibi1/main.py /tmp/todo-alibi-test
```

Output:

```
It says 'fix later,' and I have followed that instruction perfectly since 2024. It is the only order from past me I have never disobeyed.
```

Checks on `/tmp/todo-alibi-test/entry.txt`:

- UTF-8 decode: pass
- Char count (excluding trailing newline): **137** (gate 1-200)
- Byte count: 138 (137 chars + 1 newline)
- Lines: 1 content line, single trailing newline
- `main.py` asserts length 1-200 and no embedded newline before writing; no assertion fired.
