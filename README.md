# 🧠 Strategic Matchstick Engine (Nim Game AI)

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Algorithm](https://img.shields.io/badge/Algorithm-Sprague--Grundy-10B981?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge)

[🇺🇸 English](#-english) · [🇫🇷 Français](#-français)

</div>

---

## 🇺🇸 English

### Overview
An interactive implementation of the **Subtraction / Nim Game** (*Jeu des Allumettes*) featuring an unbeatable **Game Theory AI** powered by the **Sprague-Grundy theorem**, rendered with animated **Python Turtle** storm graphics.

Every match randomizes both the starting number of matchsticks (`14–25`) and the set of allowed moves, challenging the solver to compute the optimal strategy dynamically rather than relying on a hardcoded formula.

<p align="center">
  <img src="DemoAllumettes.png" alt="Strategic Matchstick Engine gameplay" width="680" />
</p>

### Key Features
- **Optimal Sprague-Grundy AI** — Computes Grundy numbers using the **Minimum Excludant (MEX)** and Nim-sum (**XOR**) to force winning states whenever mathematically possible.
- **Memoized Solver (`@lru_cache`)** — Reduces exponential recursion to $O(n \cdot |R|)$ so optimal moves compute in under a millisecond for any rule set.
- **Dynamic Rule Sets** — Randomized allowed draw counts and initial stack size on every round.
- **Custom Turtle Graphics** — Procedurally generated starry night sky, recursive fractal dead trees, clouds, and animated lightning strikes.

### Quick Start

```bash
git clone https://github.com/OthmaneBahri/Strategic-Matchstick-Engine.git
cd Strategic-Matchstick-Engine
python3 JeuAllumOrdiGagnant.py
```

---

## 🇫🇷 Français

### Présentation
Une implémentation interactive du **Jeu de Nim / Allumettes** dotée d'une **IA imbattable basée sur la Théorie des Jeux (théorème de Sprague-Grundy)** et d'une interface graphique animée avec **Python Turtle**.

À chaque partie, le nombre d'allumettes de départ et l'ensemble des coups autorisés sont tirés aléatoirement : l'IA recalcule dynamiquement la stratégie gagnante sans formule figée.

### Fonctionnalités Clés
- **IA à information parfaite** — Calcul des valeurs de Grundy via le **MEX** et la somme de Nim (**XOR**).
- **Mémoïsation (`@lru_cache`)** — Résolution quasi instantanée en $O(n \cdot |R|)$ même pour des ensembles de coups complexes.
- **Règles aléatoires** — Nouvelle configuration de jeu à chaque manche.
- **Rendu Turtle procédural** — Ciel étoilé, arbres fractals récursifs et animation d'éclairs.

### Lancement rapide

```bash
git clone https://github.com/OthmaneBahri/Strategic-Matchstick-Engine.git
cd Strategic-Matchstick-Engine
python3 JeuAllumOrdiGagnant.py
```

---

### Context
- **Stack:** Python 3 (`turtle`, `functools`, `random` — Standard Library only)
- **License:** [MIT](LICENSE)
