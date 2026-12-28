<!-- GitHub profile README for amandadiasdev: animated terminal header, research, featured projects, stack and contribution Pac-Man. -->

<p align="center">
  <img src="assets/header.svg" width="100%" alt="Animated terminal introducing Amanda Dias, Software Engineering student at Unipampa">
</p>

<p align="center">
  <a href="https://amandadiasdev.github.io"><img src="https://img.shields.io/badge/portfolio-amandadiasdev.github.io-22d3ee?style=for-the-badge&logo=githubpages&logoColor=white&labelColor=0d1117" alt="Portfolio"></a>
  <img src="https://img.shields.io/badge/Unipampa-Software%20Engineering-0891b2?style=for-the-badge&labelColor=0d1117" alt="Unipampa, Software Engineering">
  <img src="https://img.shields.io/badge/Alegrete-Brazil-67e8f9?style=for-the-badge&labelColor=0d1117" alt="Alegrete, Brazil">
</p>

## About me

I'm Amanda, a Software Engineering student at the Federal University of Pampa (Unipampa), in Alegrete, southern Brazil. I like understanding how things work under the hood, from data structures and concurrency to object-oriented design and clean, testable code.

- 🔬 Undergraduate research fellow (FAPERGS PROBIC scholarship, 2026) in **XAIID**, a project on intelligent and explainable intrusion detection for cyber-physical systems, advised by Prof. Silvio Ereno Quincozes.
- 🛡️ I train and evaluate machine learning models that detect network attacks, then use Explainable AI (XAI) to show which features made the model flag a sample.
- 🧪 I also study how AI coding agents follow a repository's conventions, with a controlled experiment of 120 Claude Code sessions.
- 💻 My portfolio at [amandadiasdev.github.io](https://amandadiasdev.github.io) shows my research and projects, including private ones.

## Featured projects

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/jev-ids/jev-ids">🛡️ Jev IDS</a></h3>
      Intrusion detection in one request. A single network flow plus five labeled examples go in, and a typed verdict comes out. On NSL-KDD the pilot reached F1 0.86, ran 4.8x faster than an LLM and raised 15x fewer false alarms than a Random Forest.
      <br><br><code>Python</code> <code>scikit-learn</code> <code>NSL-KDD</code>
    </td>
    <td width="50%" valign="top">
      <h3>🔍 TraceXAI-IDS <sub><code>private</code></sub></h3>
      Explainable IDS layer that pairs XGBoost with SHAP on ERENO IEC 61850 traffic, the protocol used in electrical substations.
      <br><br><code>Python</code> <code>XGBoost</code> <code>SHAP</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/amandadiasdev/py-pip-man">📦 PyPipMan</a></h3>
      Reads <code>pyproject.toml</code>, requirements and lock files, walks the source with the AST and reports ghost, zombie, missing, unused and outdated dependencies. Ships a CLI, a TUI and a Tkinter dashboard. Group coursework.
      <br><br><code>Python</code> <code>AST</code> <code>Click</code> <code>rich</code>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/amandadiasdev/vv-convencoes-locais-ia-publico">🤖 AI agents vs. local conventions</a></h3>
      Replication package of a controlled experiment on whether Claude Code follows the coding conventions of a Python repository, with protocol, raw data from 120 sessions and analysis scripts.
      <br><br><code>Python</code> <code>Experiment design</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/amandadiasdev/pampapos">🎓 PampaPós</a></h3>
      Academic monitoring for graduate programs, with work plans, credits, examinations and deadlines. The academic rules run on a logic engine built by the team. Group coursework.
      <br><br><code>FastAPI</code> <code>React</code> <code>TypeScript</code> <code>Firestore</code>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/amandadiasdev/loupe-ai">🔍 LoupeAI</a></h3>
      Finds contribution patterns in GitHub pull requests. A functional pipeline cleans the data, an LLM classifies each record and a Streamlit dashboard shows the report. Group coursework.
      <br><br><code>Python</code> <code>Streamlit</code> <code>LLM</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/amandadiasdev/release-planning-genetic-algorithm">🧬 Release planning with a genetic algorithm</a></h3>
      Picks the requirements of the next release, with more customer satisfaction and less risk within the team's hours. With 20 requirements it found 82% to 87% of the exact Pareto front, against 17% to 21% for random search. Group coursework.
      <br><br><code>Python</code> <code>React</code> <code>Optimization</code>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/amandadiasdev/preen-sort">🪶 Preen Sort</a></h3>
      A sorting algorithm I designed and compared with five classic ones on 9,000 arrays. It comes first on nearly sorted data and last on random data. Coursework.
      <br><br><code>Python</code> <code>C++</code> <code>Benchmark</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/amandadiasdev/balanced-search-trees">🌳 Augmented AVL Tree</a></h3>
      AVL tree with parent links and per-node metadata that answers range-maximum queries. Checked by property tests against a sorted list, a structural validator and trace comparison with an oracle.
      <br><br><code>Python</code> <code>Data structures</code> <code>Testing</code>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/amandadiasdev/simulador-bancario-threads">🏦 Bank Race Condition Lab</a></h3>
      ATM threads share one balance. Without mutual exclusion the writes overwrite each other, and a <code>Semaphore(1)</code> fixes it. An auditor finds lost updates in the trace. Operating Systems coursework.
      <br><br><code>Python</code> <code>Threads</code> <code>Concurrency</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/amandadiasdev/Archlab.ai">🏗️ Archlab.ai</a></h3>
      Prototype of a learning platform where students build real artifacts and explain their technical decisions. It runs on simulated data.
      <br><br><code>React</code> <code>TypeScript</code> <code>Tailwind CSS</code>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/amandadiasdev/taskMy">🐱 taskMy</a></h3>
      A desktop app for tasks, notes and gift lists that works offline and keeps the data on your computer.
      <br><br><code>Python</code> <code>PySide6</code> <code>React</code> <code>SQLite</code>
    </td>
  </tr>
  <tr>
    <td colspan="2" valign="top">
      <h3><a href="https://github.com/amandadiasdev/cephfs-beegfs-iozone">💾 CephFS, BeeGFS and IOZone</a></h3>
      Compares two distributed file systems and measures EXT4 and NTFS with IOZone. EXT4 wrote 4.6x faster in the sequential test on one laptop, with NTFS running through ntfs-3g. Operating Systems coursework, in a pair.
      <br><br><code>Linux</code> <code>Bash</code> <code>Python</code>
    </td>
  </tr>
</table>

## Tech stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,java,js,ts,html,css,sklearn,latex,git,github,linux&perline=11" alt="Python, Java, JavaScript, TypeScript, HTML, CSS, scikit-learn, LaTeX, Git, GitHub, Linux">
</p>

## Contribution Pac-Man

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/amandadiasdev/amandadiasdev/output/pacman-contribution-graph-dark.svg?v=2">
    <img src="https://raw.githubusercontent.com/amandadiasdev/amandadiasdev/output/pacman-contribution-graph.svg?v=2" alt="Pac-Man eating the contribution graph">
  </picture>
</p>
