![RGL GPU Scheduler](docs/banner.svg)

# RGL GPU Scheduler

[English](README.md) · [MIT](LICENSE) · [Validation](docs/VALIDATION.md)

Polityka wyboru zadania GPU: kolejność FIFO, ograniczone przyspieszenie dla załadowanego modelu oraz bariery zadań wyłącznych.

![Workflow](docs/flow.svg)

## Uruchomienie

Python 3.9+, biblioteka standardowa.

    git clone https://github.com/RGL-Ai-Lab/RGL-GPU-Scheduler.git
    cd RGL-GPU-Scheduler
    python3 scheduler.py examples/heads.json

## Ograniczenia

Wyłącznie decyzja, bez rezerwacji GPU, blokady między procesami lub uruchamiania inferencji. Wykonawca musi zapewnić atomowe przydzielanie zasobu. Nieudokumentowane źródło nie jest pustą kolejką.

## Testy

    python3 -B -m unittest -v

[RGL Open Source](https://github.com/RGL-Ai-Lab) · [YouTube](https://www.youtube.com/channel/UCF1jxJh6JCfRQazdSQlh79g) · [Patronite](https://patronite.pl/retrogaminglab)
