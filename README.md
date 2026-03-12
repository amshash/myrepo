# myrepo

## Cleanup script for old downloads

This repository now includes `cleanup_downloads.py`, a Python script to delete files and directories older than 90 days from `/user/download/`.

### Usage

```bash
python3 cleanup_downloads.py
```

### Helpful options

- Dry run (no deletion):

  ```bash
  python3 cleanup_downloads.py --dry-run
  ```

- Custom path:

  ```bash
  python3 cleanup_downloads.py --path /user/download/
  ```

- Custom age threshold:

  ```bash
  python3 cleanup_downloads.py --days 120
  ```
