# Complete replay traces
Validate the split part hashes, then reconstruct each trace:
```sh
for name in normal cross legacy-main; do
  sha256sum -c "$name.parts.sha256"
  cat "$name".log.zst.part-* | zstd -qd > "$name.log"
done
sha256sum -c uncompressed-log-sha256.txt
```
