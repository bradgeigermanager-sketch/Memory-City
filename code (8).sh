# 1. Fix Adapter.train() in src/core/types.py (Part 8A) — REQUIRED
# 2. Fix Q4 hack in src/quests/quest4_trauma.py (Part 8A) — REQUIRED

# 3. Run tests
python -m pytest tests/ -v
# OR if pytest not installed:
python tests/test_all.py
# Expected: 18/18 passed

# 4. Run full game
python main.py
# Expected: Q1 DRAW, Q2 WIN, Q3 WIN, Q4 WIN/DRAW, Q5 DRAW/LOSE, Q6 DRAW, Q7 WIN, Q8 WIN
# Total: 5-6 Wins -> Game Win = True
# Tech Unlocked: T1, T2, T3, T5

# 5. Run simulator
python src/engine/simulator.py
# Expected: Maya Win Rate ~90%, Leo ~10%

# 6. Run one quest
python src/quests/quest1_birthday.py
python src/quests/quest3_exam.py