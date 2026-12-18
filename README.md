![RGL GPU Scheduler](docs/banner.svg)

# RGL GPU Scheduler

[Polski](README.pl.md) · [MIT](LICENSE) · [Validation](docs/VALIDATION.md)

Pure scheduling policy extracted from RGL's global GPU ordering. Selects among visible queue heads with bounded resident-model affinity, FIFO aging and exclusive barriers.

![Workflow](docs/flow.svg)

## Quick start

Python 3.9+; standard library.

    git clone https://github.com/RGL-Ai-Lab/RGL-GPU-Scheduler.git
    cd RGL-GPU-Scheduler
    python3 scheduler.py examples/heads.json

## Scope and limitations

Decision only; no GPU reservation, process control, inference, or cross-process locking. Supply one verified head per source and enforce atomic admission separately. Unknown sources must not be presented as empty. No claim of measured speedup.

## Tests

    python3 -B -m unittest -v

[RGL Open Source](https://github.com/RGL-Ai-Lab) · [YouTube](https://www.youtube.com/channel/UCF1jxJh6JCfRQazdSQlh79g) · [Patronite](https://patronite.pl/retrogaminglab)
