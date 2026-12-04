
# ARENA-X
### Adaptive Reinforcement Learning Environment for Multi-Agent Tactical Combat

ARENA-X is a multi-agent tactical combat simulation designed to explore how reinforcement learning agents learn, adapt, compete, and coordinate in dynamic environments.

The project focuses on training intelligent agents using **Proximal Policy Optimization (PPO)** and **Multi-Agent Proximal Policy Optimization (MAPPO)**, with extensions into self-play, curriculum learning, and adaptive opponent strategies.

---

## Project Objectives

- Build a custom 2D tactical combat simulation using Python.
- Develop autonomous agents capable of navigating, aiming, attacking, and coordinating.
- Implement and compare PPO and MAPPO.
- Explore multi-agent cooperation and competition.
- Investigate self-play and curriculum learning.
- Evaluate agent performance across different maps and opponents.

## Game Overview

ARENA-X is designed around a 2v2 tactical combat environment.

| Feature | Description |
|---|---|
| Game mode | 2v2 team combat |
| Environment | 2D top-down arena |
| Teams | Blue vs Red |
| Objectives | Combat and objective control |
| Agents | Autonomous reinforcement learning agents |
| Physics | Movement, projectiles, collisions |
| Maps | Geometric arenas with obstacles |

### Planned Game Mechanics

- Player movement and directional aiming
- Projectile-based combat
- Health and elimination mechanics
- Obstacles and arena boundaries
- Capture zones and team objectives
- Multiple maps and opponent strategies

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Game simulation | Pygame |
| Numerical computing | NumPy |
| Deep learning | PyTorch |
| RL environment interface | PettingZoo / Gymnasium |
| RL algorithms | PPO / MAPPO |
| Data analysis | Pandas / Scikit-learn |
| Visualization | Matplotlib / TensorBoard |
| Dashboard | Streamlit |
| Version control | Git / GitHub |

## Project Architecture

```text
ARENA-X/
│
├── game/
│   ├── main.py
│   ├── arena.py
│   ├── player.py
│   ├── projectile.py
│   ├── collision.py
│   ├── renderer.py
│   └── game_manager.py
│
├── environment/
│   ├── arena_env.py
│   ├── observations.py
│   ├── actions.py
│   └── rewards.py
│
├── agents/
│   ├── scripted_agent.py
│   ├── actor.py
│   └── critic.py
│
├── algorithms/
│   ├── ppo.py
│   └── mappo.py
│
├── training/
│   ├── train_ppo.py
│   ├── train_mappo.py
│   └── self_play.py
│
├── evaluation/
│   ├── benchmark.py
│   └── metrics.py
│
├── dashboard/
│   └── app.py
│
├── checkpoints/
├── experiments/
├── requirements.txt
└── README.md
```

## Reinforcement Learning Approach

### 1. PPO Baseline

Implement Proximal Policy Optimization as the initial reinforcement learning baseline.

### 2. MAPPO

Extend the system to Multi-Agent PPO, allowing multiple agents to learn coordinated strategies.

### 3. Self-Play

Train agents against previous versions of themselves and different opponent strategies.

### 4. Curriculum Learning

Gradually increase environment difficulty to help agents learn more complex behaviours.

## Evaluation Metrics

Agent performance will be evaluated using:

- Win rate
- Average episode reward
- Damage dealt and received
- Survival time
- Objective control time
- Team coordination
- Generalization to unseen maps and opponents

Experiments will compare algorithms and training strategies using consistent evaluation conditions.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Kr1sh-ctrl/ARENA-X.git
cd ARENA-X
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

Install the CUDA-enabled PyTorch build separately using the official PyTorch installation selector.

## Current Development Status

**Phase 1 — Game Environment**
- [x] Initial Pygame setup
- [x] Player movement
- [x] Player aiming
- [x] Projectile creation and movement
- [x] Initial geometric arena design
- [ ] Wall and boundary collision
- [ ] Damage and elimination integration
- [ ] Complete 2v2 match loop

**Phase 2 — RL Environment**
- [ ] PettingZoo environment interface
- [ ] Observation and action spaces
- [ ] Reward system
- [ ] Scripted opponent agents

**Phase 3 — Reinforcement Learning**
- [ ] PPO implementation
- [ ] MAPPO implementation
- [ ] Training pipeline
- [ ] Checkpoint management

**Phase 4 — Research and Evaluation**
- [ ] Self-play training
- [ ] Curriculum learning
- [ ] Benchmarking and ablation studies
- [ ] Performance dashboard

## Team

ARENA-X is being developed by a three-member student team.

| Role | Responsibility |
|---|---|
| Game & Environment | Simulation, mechanics, maps, RL environment |
| RL Engineering | PPO, MAPPO, neural networks, training |
| Research & Evaluation | Self-play, experiments, metrics, visualization |

## Project Vision

The long-term goal of ARENA-X is to create a research-oriented multi-agent combat simulation where intelligent agents learn increasingly sophisticated tactical behaviours through cooperation, competition, and adaptation.
