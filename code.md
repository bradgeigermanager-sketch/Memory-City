# Memory City v3.1

A memory is not a file. It is a pattern of strengthened synapses (Chemical)
that must be rebuilt every time you use it (Stages), interpreted as a story
(Conceptual), and translated between Chemical and Conceptual languages by
adapters (Translation).

Win = Alignment = 100 - |Confidence - Accuracy|

## Run
python src/engine/game.py --quest q1
python src/engine/game.py --quest q3
python src/engine/game.py --quest q4
python -m pytest tests/

## Structure
src/chemical/    — S1 Chemical City
src/conceptual/  — S2 Conceptual City
src/stages/      — S3 Five Stages (FSRS + MINERVA 2 built-in)
src/bridges/     — S4 Six Bridges
src/loops/       — S5 Four Loops
src/glitches/    — S6 Glitches
src/fixes/       — S7 Fixes
src/translation/ — S8 Transformers + Adapters
src/integration/ — S9 Repo Glue
src/quests/      — Q1-Q8
src/tech_tree/   — T1-T5
src/engine/      — Game + Dashboard + Simulator