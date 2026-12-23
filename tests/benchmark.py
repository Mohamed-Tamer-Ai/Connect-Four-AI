"""Benchmark: speed of the AI, effect of Alpha-Beta, and strength of each level against the others.

Run: python tests/benchmark.py          (default 10 games per pairing)
     python tests/benchmark.py 20       (20 games per pairing)
"""

# ==============================================================================
# [EN] Module: tests/benchmark.py — Pruning speedup, level speed & tournament
# [AR] الملف: قياس تسريع التقليم وسرعة كل مستوى صعوبة وإقامة دوري مقارنة بين المستويات
# ==============================================================================

import os
import random
import sys
import time

# [EN] Add project root to sys.path so benchmark.py runs from any directory.
# [AR] إضافة المجلد الرئيسي لمسار البحث لتشغيل أداة القياس من أي مكان
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ai.difficulty import DIFFICULTY_LEVELS
from ai.evaluation import evaluate
from ai.minimax import minimax_decision
from game.connect_four import ConnectFour
from players.ai_player import AIPlayer

# [EN] Depth limits for plain vs pruned benchmark tables and random opening plies.
# [AR] حدود العمق لمقارنة البحث الصريح والمقلم وعدد النقلات الافتتاحية العشوائية في الدوري
MAX_PLAIN_DEPTH = 5     # plain minimax gets too slow after this depth
MAX_PRUNED_DEPTH = 7
RANDOM_OPENING = 2      # random first moves in the tournament, so games between fixed levels differ


# [EN] Measure elapsed wall-clock time and visited node count for one AI decision.
# [AR] قياس الزمن الفعلي وعدد العقد التي زارها البحث لاتخاذ قرار واحد
def measure(game, state, depth, prune):
    """Return (seconds, nodes) needed to choose a move in `state`."""
    stats = {"nodes": 0}
    start = time.perf_counter()
    minimax_decision(game, state, depth, evaluate, prune=prune, stats=stats)
    return time.perf_counter() - start, stats["nodes"]


# [EN] Print depth-by-depth table comparing plain Minimax against Alpha-Beta + move ordering.
# [AR] طباعة جدول مقارنة بين البحث الصريح والتقليم من حيث عدد العقد والزمن ومعامل التسريع
def pruning_table(game):
    """Time and nodes for the first move at each depth, with and without Alpha-Beta."""
    print("== First move: plain Minimax vs Alpha-Beta (with move ordering) ==")
    print(f"{'depth':>5} | {'minimax nodes':>13} {'time':>8} | {'alpha-beta nodes':>16} {'time':>8} | {'speed-up':>8}")
    state = game.initial_state()
    for depth in range(1, MAX_PRUNED_DEPTH + 1):
        ab_time, ab_nodes = measure(game, state, depth, prune=True)
        if depth <= MAX_PLAIN_DEPTH:
            mm_time, mm_nodes = measure(game, state, depth, prune=False)
            print(f"{depth:>5} | {mm_nodes:>13,} {mm_time:>7.3f}s | {ab_nodes:>16,} {ab_time:>7.3f}s | "
                  f"{mm_time / ab_time:>7.1f}x")
        else:
            print(f"{depth:>5} | {'-':>13} {'-':>8} | {ab_nodes:>16,} {ab_time:>7.3f}s | {'-':>8}")
    print()


# [EN] Run one full self-play game per level and report avg/max latency and avg nodes.
# [AR] لعب مباراة كاملة لكل مستوى ضد نفسه وطباعة متوسط وأبطأ زمن ومتوسط عدد العقد
def speed_per_level(game):
    """Time per move of each level over one full game against itself (average and slowest)."""
    print("== Time per move (one full game, level vs itself) ==")
    for level in DIFFICULTY_LEVELS:
        player = AIPlayer(level)
        state, times, nodes = game.initial_state(), [], []
        while not game.is_terminal(state):
            action = player.choose_action(game, state)
            times.append(player.last_stats["time"])
            nodes.append(player.last_stats["nodes"])
            state = game.result(state, action)
        print(f"{level:7s} depth {DIFFICULTY_LEVELS[level]['depth']}: "
              f"average {sum(times) / len(times):.3f}s, slowest {max(times):.3f}s, "
              f"average nodes {sum(nodes) // len(nodes):,}, moves {len(times)}")
    print()


# [EN] Headless match starting after RANDOM_OPENING moves so deterministic AIs vary games.
# [AR] تشغيل مباراة بدون واجهة بعد نقلتين عشوائيتين حتى تتنوع المباريات بين المستويات الثابتة
def play_match(game, first, second, rng):
    """Play one game (after RANDOM_OPENING random moves) and return the winner (0 = draw)."""
    players = {1: first, 2: second}
    state = game.initial_state()
    for _ in range(RANDOM_OPENING):
        state = game.result(state, rng.choice(game.actions(state)))
    while not game.is_terminal(state):
        state = game.result(state, players[game.player(state)].choose_action(game, state))
    return state.winner


# [EN] Round-robin tournament swapping first player every game for fair win/draw/loss counts.
# [AR] دوري كامل بين المستويات الثلاثة مع تبادل البداية لضمان عدالة نتائج الفوز والخسارة والتعادل
def tournament(game, games_per_pairing):
    """Round robin between the levels; each level starts half of the games."""
    print(f"== Tournament ({games_per_pairing} games per pairing, {RANDOM_OPENING} random opening moves) ==")
    rng = random.Random(42)
    levels = list(DIFFICULTY_LEVELS)
    for i, a in enumerate(levels):
        for b in levels[i + 1:]:
            wins_a = wins_b = draws = 0
            for g in range(games_per_pairing):
                a_starts = g % 2 == 0
                first, second = (AIPlayer(a), AIPlayer(b)) if a_starts else (AIPlayer(b), AIPlayer(a))
                winner = play_match(game, first, second, rng)
                if winner == 0:
                    draws += 1
                elif (winner == 1) == a_starts:
                    wins_a += 1
                else:
                    wins_b += 1
            print(f"{a:>6} vs {b:<6}: {a} wins {wins_a:>2} | draws {draws:>2} | {b} wins {wins_b:>2}")
    print()


# [EN] Orchestrate all three benchmark suites (pruning, latency, tournament).
# [AR] تشغيل اختبارات القياس الثلاثة بالترتيب وطباعة تقاريرها
def main():
    """Run the three benchmarks."""
    games = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    game = ConnectFour()
    pruning_table(game)
    speed_per_level(game)
    tournament(game, games)


if __name__ == "__main__":
    main()
