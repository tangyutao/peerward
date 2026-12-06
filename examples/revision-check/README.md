# Fictional revision-anchor example

All content here is synthetic. From the repository root:

```console
python peerward/scripts/check_revision.py --root examples/revision-check ledger.json
```

Expected exit status: 0. `R1-1` has a present quote, differing file bytes, and an
anchor absent from the baseline. `R1-2` remains planned and produces no completed
change claim. This does **not** establish that the theorem or contribution was
correctly revised, that the experiment was run, or that reviewer concerns are
resolved. See the [checker guide](../../peerward/references/revision-checker.md).
