# 2026-12-23 evening research bundles

These compact source-and-receipt archives preserve independent experiments without putting large unclosed candidate masks in the public repository. All three reports distinguish the rigorous local or conditional results from actual interval inclusion. Read [Hazel's structural and dependency work](hazel.md), [the 4.27 short-language and adaptive-height experiments](island.md), and [the Short13 induced-return work](low-transfer.md). The short-language classifications already independently checked in [PR #112](https://github.com/K-Yamada-2002/Berstein/pull/112) remain in main; this draft does not expand the recorded spectral interval.

Extract the packages into the following directories of a clean copy of this research branch (or use an independent scratch copy and the specific reproduction commands in each package):

```sh
mkdir -p research/2026-12-23-hazel-evening research/2026-12-23-island-evening research/2026-12-23-low-transfer-evening
for part in hazel island low-transfer; do
  tar -xJf "research/2026-12-23-evening-bundles/$part-source.tar.xz" -C "research/2026-12-23-$part-evening"
done
```

The package contains the full readable source, fixed small inputs and receipts. Run its README/REPRODUCE instructions and independent replay before using a proof. Time-capped exploratory checkpoint states are not accepted certificates and are stored separately for continuation. No changes to the upstream pin or interval registry.
