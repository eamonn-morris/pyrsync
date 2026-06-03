# about

basic rsync wrapper for python

## usage

```bash
uv run rsync.py /home/eamonn/files user@server:/backup/
uv run rsync.py /home/eamonn/files user@server:/backup/ --ssh-key "~/.ssh/id_ed25519"
uv run rsync.py /home/eamonn/files user@server:/backup/ --options --delete --exclude .git
```
