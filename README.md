# PUSL2018 Coursework (C1) - Group X

## Monte Carlo Simulation and Statistical Investigation

---

## Overview

This coursework investigates probability concepts through computational simulation, mathematical modelling, statistical analysis, and experimental evaluation.

Two independent investigations are undertaken:

1. Monte Carlo Simulation (Archery Target)
2. Birthday Problem Investigation

The project combines theoretical probability with simulation-based experimentation to analyse and compare expected and observed outcomes.

---

## Project Scope

### Task 1 - Monte Carlo Simulation (Archery Target)

This investigation examines the probability of an arrow striking a circular target positioned within a square backboard.

The study includes:

- Random point generation using Monte Carlo methods
- Hit probability estimation
- Approximation of π through simulation
- Convergence analysis across increasing sample sizes
- Investigation of a smaller bullseye target (radius = 0.5 m)

Simulation experiments are conducted using:

- 1,000 trials
- 10,000 trials
- 100,000 trials
- 1,000,000 trials

Each experiment is repeated ten times and analysed statistically.

---

### Task 2 - Birthday Problem Investigation

This investigation examines the probability that at least two individuals within a group share the same birthday.

The study includes:

- Exact probability calculation using counting techniques
- Simulation-based probability estimation
- Comparison between theoretical and simulated results
- Identification of the smallest group size for which the probability exceeds 0.5

Simulation experiments are performed using a group size of 23 individuals across 500 trials.

---

### Extension Investigation

An additional investigation is conducted beyond the minimum coursework requirements to further explore probabilistic behaviour and provide supplementary analytical insights.

---

## Project Deliverables

The project consists of:

- Python source code
- Simulation datasets
- Statistical analyses
- Excel workbook
- Supporting documentation
- Final coursework report

---

## Repository Structure

```text
group-x-PUSL2018/

├── README.md

├── src/
│   ├── task1_archery.py
│   └── task2_birthday.py

├── data/
│   ├── archery_results.csv
│   └── birthday_results.csv

├── docs/
│   ├── task1_theory.md
│   ├── task2_theory.md
│   └── bonus_extension.md

├── excel/
│   └── simulation_results.xlsx

└── report/
    └── coursework_report.docx
```

---

## Experimental Configuration

### Task 1

Simulation parameters:

- 1,000 trials
- 10,000 trials
- 100,000 trials
- 1,000,000 trials
- Ten repetitions per experimental configuration

Recorded results:

- Hit probability
- Estimated value of π
- Mean
- Mode

### Task 2

Simulation parameters:

- Group size: 23 individuals
- 500 simulation trials

Recorded results:

- Exact probability
- Simulated probability
- Minimum group size with probability greater than 0.5

---

## Statistical Analysis

Simulation outcomes are evaluated using:

- Mean calculations
- Mode calculations
- Comparative statistical analysis
- Graphical visualisation
- Interpretation of experimental observations

The complete statistical analysis is presented within the Excel workbook and final report.

---

## Software and Tools

### Programming Language

- Python 3

### Python Libraries

- random
- math
- statistics
- csv

### Supporting Software

- Microsoft Excel
- Microsoft Word
- Git
- GitHub

---

## Team Responsibilities

Project activities were distributed across:

- Simulation development
- Mathematical modelling
- Experimental execution
- Statistical analysis
- Spreadsheet development
- Documentation
- Quality assurance
- Project coordination

A detailed record of individual contributions is provided within the final report.

---

## Version Control

Git and GitHub were used throughout the project to support collaborative development, contribution tracking, version management, and integration of project components.

Development work was managed through independent branches, commits, and pull requests to ensure traceable contributions and maintain project consistency.

---

## Academic Integrity

All sources, references, and supporting materials used during the completion of this coursework are acknowledged appropriately within the accompanying report in accordance with academic integrity requirements.