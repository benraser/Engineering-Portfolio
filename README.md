# Python-Engineering-Portfolio

> **Full Engineering Portfolio (PDF):** View my broader mechanical engineering portfolio (CAD, FEA, composites, machining, and hardware prototypes) in [`Portfolio/Benjamin_Raser_Engineering_Portfolio.pdf`](01_Portfolio/Benjamin_Raser_Engineering_Portfolio.pdf).

Collection of applied Python scripts for materials and structural data analysis, engineering calculators, plotting templates, and interactive games by **Benjamin Raser** (Mechanical Engineering, University of Vermont).

## Featured Plots

| AISI 4130 Quenched Stress–Strain | Fatigue Pre-Cracking ($\Delta K$ vs. $a$) |
| :---: | :---: |
| ![4130 Quenched Stress-Strain](02_Graphing%20codes/Eng%20Stress%20vs%20Strain%20Curves/4130%20-%20Quenched%20SVS.png) | ![Fatigue Pre-Cracking](02_Graphing%20codes/CT12.5%20Testing/Load%20vs%20CMOD%20-%20KIC%20-%20Stage%201%202.png) |

## Interactive Applications

| 2048 (`03_Games/2048 Game.py`) | Block Blast (`03_Games/Block Blast Game.py`) |
| :---: | :---: |
| <img src="03_Games/2048%20Game.png" alt="2048 Python Game" width="280" /> | <img src="03_Games/Block%20Blast.png" alt="Block Blast Python Game" width="460" /> |


## Repository Structure

```text
Python-Engineering-Portfolio/
├── Portfolio/                          # Engineering portfolio PDF (CAD, hardware & projects)
├── Games/                              # Interactive Python games (2048, Block Blast, etc.)
├── Graphing codes/                     # Data analysis & visualization scripts + generated plots
│   ├── Circuits/                       # Circuit, sensor, and electrical characteristic plots
│   ├── CT12.5 Testing/                 # Compact tension (CT12.5) fracture testing scripts & data
│   ├── Eng Stress vs Strain Curves/    # Engineering stress-strain analysis and plots
│   ├── Load vs Displacement Graphs/    # Load-displacement curves and post-processing scripts
│   ├── RAW Data/                       # Source CSV and data files referenced by plotting scripts
│   └── True Stress vs Strain Curves/   # True stress-strain calculations and plots
├── Templates/                          # Reusable plotting and curve-fitting templates
├── zCalculators/                       # Engineering and mathematical calculation utilities
└── README.md                           # Repository overview and usage instructions