"""
Gridworld environment registration for reinforcement learning.
"""

from gymnasium.envs.registration import register
from hw4_rl.envs.gym_gridworld.envs.gridworld_env import GridworldEnv

# Explicitly register both versions of the environment
register(
    id="gridworld-v0",
    entry_point="hw4_rl.envs.gym_gridworld.envs.gridworld_env:GridworldEnv",
    kwargs={"map_file": "plan0.txt"},
)

register(
    id="gridworld-v1",
    entry_point="hw4_rl.envs.gym_gridworld.envs.gridworld_env:GridworldEnv",
    kwargs={"map_file": "plan1.txt"},  # ✅ This is the crucial difference
)

__all__ = ["GridworldEnv"]
