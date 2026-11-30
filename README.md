
# Finding Network Motifs in an Email Network

**CS1005 – Discrete Structures (Fall 2026) Course Project**

This project looks for network motifs (over-represented three-node patterns) in the directed *email-Eu-core* network. It compares the communication structure of two departments by counting directed triads and testing them against randomized networks.

## Group Members

| Name | Roll No. | Section | Role |
|---|---|---|---|
| Hussain Abbas | 24i-0788 | A | Group Leader |
| Ghulam Hussain | 24i-0745 | A | Member |

Group number: `R = 788 + 745 = 1533`

## Assigned Parameters (R = 1533)

| Parameter | Value |
|---|---|
| Group number (R) | 1533 |
| Pair number (`R mod 190`) | 13 |
| Top-20 department indices | (0, 14) |
| Department A | 14 |
| Department B | 5 |
| Random networks per department (`20 + R mod 31`) | 34 |
| Swap-attempt multiplier (`5 + R mod 6`) | 8 |
| Swap attempts per network (Department A) | 12,048 |
| Swap attempts per network (Department B) | 1,176 |
| Random seed | 1533 |

## Method

1. **Load and clean.** Load the edge list and department labels. Self-loops and duplicate edges are removed.
2. **Rank departments.** Rank departments by their number of internal edges, breaking ties using the smaller department ID. The top 20 are paired in lexicographic order, and the assigned pair is selected using `R mod 190`.
3. **Extract induced subgraphs.** Construct the induced subgraph of each assigned department, keeping only edges whose endpoints belong to the same selected department.
4. **Triad census.** Every connected triple of nodes is classified into one of the 13 connected directed triad classes. Each class has a canonical code: the smallest 6-bit edge code over all six node orderings. Connected triples are enumerated using pairs of neighbours, and duplicates are removed.
5. **Randomization.** Double-edge swaps generate random graphs that preserve every node's in-degree and out-degree. Swaps that would create self-loops or duplicate edges are rejected, and rejected swaps still count as attempts. Each randomized network starts from the original graph. Network `i` uses seed `R + i`, making the results reproducible. Degree preservation is verified using assertions.
6. **Z-scores.** For each class, `Z = (actual - mean_random) / std_random`, using the population standard deviation. If the standard deviation is zero, Z is set to zero.
7. **Classification.** `Z > 2` is a **motif**, `Z < -2` is an **anti-motif**, and anything else is **neither**.
8. **Visualization.** A grouped bar chart compares the Z-scores of both departments across all 13 triad classes, with dashed lines at +2 and -2.

## Project Structure

```
Discrete-project/
├── data/
│   ├── email-Eu-core.txt
│   └── email-Eu-core-department-labels.txt
├── results/
│   └── motif_zscores_R1533.png
├── src/
│   ├── graph_utils.py
│   ├── motifs.py
│   ├── randomization.py
│   ├── significance.py
│   ├── visualization.py
│   └── main.py
├── verify_census.py
├── requirements.txt
├── .gitignore
└── README.md
```

| File | Description |
|---|---|
| `graph_utils.py` | Data loading, cleaning, department ranking, parameter derivation and induced subgraphs |
| `motifs.py` | Canonical triad classification and census |
| `randomization.py` | Degree-preserving double-edge swaps |
| `significance.py` | Random network analysis and Z-score computation |
| `visualization.py` | Grouped Z-score bar chart |
| `main.py` | Runs the complete project pipeline |
| `verify_census.py` | Verifies our triad census against NetworkX |
| `requirements.txt` | External Python dependencies |

## Hand Example for `triad_class` (T3)

Take the directed 3-cycle on nodes `a, b, c` with edges `a→b`, `b→c`, and `c→a`.

The fixed bit encoding is:

| Bit | Edge |
|---|---|
| 0 | 0→1 |
| 1 | 0→2 |
| 2 | 1→0 |
| 3 | 1→2 |
| 4 | 2→0 |
| 5 | 2→1 |

- Ordering `(x0, x1, x2) = (a, b, c)`: the edges `0→1` (bit 0), `1→2` (bit 3) and `2→0` (bit 4) are present, so the code is 1 + 8 + 16 = **25**.
- Ordering `(a, c, b)`: the edges `0→2` (bit 1), `2→1` (bit 5) and `1→0` (bit 2) are present, so the code is 2 + 32 + 4 = **38**.

The codes for all six orderings are:

| Ordering | Code |
|---|---|
| (a, b, c) | 25 |
| (a, c, b) | 38 |
| (b, a, c) | 38 |
| (b, c, a) | 25 |
| (c, a, b) | 25 |
| (c, b, a) | 38 |

The minimum over all six orderings is **25**.

The 13 connected canonical codes, in ascending order, are:

```
3, 6, 7, 10, 11, 15, 21, 23, 25, 27, 30, 31, 63
```

Since 25 is the ninth entry in the list, the triad belongs to **Class 9**.

```python
triad_class(0, 1, 2, {(0, 1), (1, 2), (2, 0)})
```

Returns:

```
9
```

## Requirements

- Python 3.9 or newer
- `matplotlib`
- `networkx`

NetworkX is used **only** in `verify_census.py` to check our T4 counts against `nx.triadic_census`, as allowed by the project statement. The NetworkX triad classes are mapped to the canonical class ordering specified in the project.

All core triad classification, counting, randomization and Z-score calculations are implemented independently without using built-in graph library functions.

## Installation

Clone the repository:

```bash
git clone https://github.com/hussainabbas00/Discrete-project.git
cd Discrete-project
```

Create a virtual environment (optional but recommended):

```bash
python -m venv venv
```

Activate the virtual environment on macOS or Linux:

```bash
source venv/bin/activate
```

For Windows Command Prompt:

```cmd
venv\Scripts\activate
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

The required dataset files are already included in the `data/` directory, so no additional dataset download is necessary.

## Usage

Run the following commands from the project root directory.

### Run the Full Analysis

```bash
python -m src.main
```

This performs the complete analysis and:

- Loads and cleans the dataset.
- Calculates the assigned project parameters.
- Constructs the two department subgraphs.
- Counts all 13 connected triad classes.
- Generates 34 randomized networks for each department.
- Verifies degree preservation using assertions.
- Computes the Z-scores.
- Classifies triads as motifs, anti-motifs or neither.
- Generates and saves the grouped Z-score bar chart.

The chart is saved to:

```
results/motif_zscores_R1533.png
```

### Verify the Triad Census Against NetworkX

```bash
python -m verify_census
```

This compares our census with `networkx.triadic_census` for Departments 14 and 5.

If both department censuses match, the program prints:

```
All verification checks passed!
```

## Results

### Dataset Preprocessing (T1)

| Property | Value |
|---|---:|
| Total nodes | 1,005 |
| Total departments | 42 |
| Original edges | 25,571 |
| Self-loops removed | 642 |
| Duplicate edges removed | 0 |
| Cleaned edges | 24,929 |

### Top-20 Department Ranking (T1)

Departments are ranked by their internal edge counts after preprocessing.

| Index | Department ID | Internal Edges |
|---:|---:|---:|
| 0 | 14 | 1,506 |
| 1 | 4 | 1,167 |
| 2 | 7 | 679 |
| 3 | 21 | 601 |
| 4 | 1 | 502 |
| 5 | 10 | 472 |
| 6 | 17 | 441 |
| 7 | 0 | 426 |
| 8 | 15 | 357 |
| 9 | 11 | 339 |
| 10 | 19 | 306 |
| 11 | 13 | 279 |
| 12 | 16 | 236 |
| 13 | 36 | 208 |
| 14 | 5 | 147 |
| 15 | 9 | 146 |
| 16 | 8 | 134 |
| 17 | 22 | 118 |
| 18 | 37 | 99 |
| 19 | 20 | 70 |

Since `1533 mod 190 = 13`, the assigned pair of indices is `(0, 14)`, corresponding to Departments 14 and 5.

### Department Subgraphs (T2)

| Property | Department A | Department B |
|---|---:|---:|
| Department ID | 14 | 5 |
| Nodes | 92 | 18 |
| Internal edges | 1,506 | 147 |
| Random networks | 34 | 34 |
| Swap attempts per network | 12,048 | 1,176 |

### Triad Census (T4)

| Class | Canonical Code | Department A | Department B |
|---:|---:|---:|---:|
| 1 | 3 | 1,245 | 8 |
| 2 | 6 | 1,148 | 20 |
| 3 | 7 | 5,105 | 61 |
| 4 | 10 | 735 | 12 |
| 5 | 11 | 230 | 11 |
| 6 | 15 | 611 | 22 |
| 7 | 21 | 2,297 | 39 |
| 8 | 23 | 4,750 | 62 |
| 9 | 25 | 22 | 0 |
| 10 | 27 | 319 | 28 |
| 11 | 30 | 209 | 29 |
| 12 | 31 | 1,555 | 105 |
| 13 | 63 | 1,343 | 78 |

### Degree-Preserving Randomization (T5)

Randomized networks are generated using double-edge swaps.

For two selected directed edges:

```
(a, b) and (c, d)
```

The proposed replacement edges are:

```
(a, d) and (c, b)
```

The swap preserves the out-degrees of `a` and `c` and the in-degrees of `b` and `d`.

Any swap that creates a self-loop or duplicate edge is rejected. Rejected swaps still count towards the total number of attempts.

The original and randomized degree sequences are compared using assertions to ensure that every node's in-degree and out-degree remain unchanged.

### Z-Scores and Motif Classification (T6)

| Class | Department A Z-Score | Department A Classification | Department B Z-Score | Department B Classification |
|---:|---:|---|---:|---|
| 1 | -24.4533 | Anti-motif | -1.8041 | Neither |
| 2 | -24.8754 | Anti-motif | -1.0426 | Neither |
| 3 | 4.2560 | Motif | 1.2900 | Neither |
| 4 | -25.0565 | Anti-motif | -1.3648 | Neither |
| 5 | -13.1971 | Anti-motif | -1.3451 | Neither |
| 6 | -11.1380 | Anti-motif | -0.7347 | Neither |
| 7 | -6.7905 | Anti-motif | -1.1940 | Neither |
| 8 | 33.9612 | Motif | 1.7031 | Neither |
| 9 | -11.3385 | Anti-motif | -1.4355 | Neither |
| 10 | -21.3637 | Anti-motif | -1.2095 | Neither |
| 11 | -12.6872 | Anti-motif | 2.6678 | Motif |
| 12 | 0.4797 | Neither | -1.8393 | Neither |
| 13 | 32.3681 | Motif | 1.7522 | Neither |

Summary:

| Classification | Department A | Department B |
|---|---|---|
| Motifs | Classes 3, 8 and 13 | Class 11 |
| Anti-motifs | Classes 1, 2, 4, 5, 6, 7, 9, 10 and 11 | None |
| Neither | Class 12 | All classes except 11 |

### Z-Score Comparison Chart (T7)

The grouped bar chart compares the Z-scores of both departments for all 13 connected triad classes.

The dashed lines at +2 and -2 represent the motif and anti-motif thresholds, respectively.

![Triad Motif Z-Scores for R = 1533](results/motif_zscores_R1533.png)

### Comparison of Department Communication (T8)

Department A (ID 14) exhibits a more varied and pronounced motif profile than Department B (ID 5). Department A has three significant motifs (Classes 3, 8 and 13), while Department B has only one (Class 11). Department A also has nine anti-motifs (Classes 1, 2, 4, 5, 6, 7, 9, 10 and 11), meaning these patterns occur significantly less often than expected in randomized networks with the same in-degree and out-degree sequences. In Department B, every class except Class 11 is neither a motif nor an anti-motif.

The three motifs in Department A involve reciprocal (two-way) email communication:

- **Class 3 (Z ≈ 4.26):** A mutual pair in which one of the two also sends an email to a third person.
- **Class 8 (Z ≈ 33.96):** One person in two-way contact with two others who are not connected to each other.
- **Class 13 (Z ≈ 32.37):** A fully mutual triangle, where all three people email each other in both directions.

Classes 8 and 13 have the largest Z-scores. This suggests that Department A exhibits a strong tendency towards reciprocal communication and closely connected groups beyond what its degree sequence alone would predict.

This interpretation is also supported by its anti-motifs. Classes 1, 2 and 4 represent one-way patterns without reciprocation, while Class 9 represents a directed three-cycle. These patterns occur far less frequently than expected under the degree-preserving null model.

Department B's only motif is **Class 11 (Z ≈ 2.67)**, in which one person sends emails to both members of a mutual pair. Unlike the fully reciprocal patterns observed in Department A, this motif represents a mutual pair receiving communication from a third person.

The remaining Z-scores in Department B fall between -2 and +2, indicating that these patterns do not meet the project's significance thresholds.

Department B is also considerably smaller, with 18 nodes and 147 internal edges, compared to 92 nodes and 1,506 internal edges in Department A. Differences in network size may influence the variability and statistical power of motif analysis and should therefore be considered when interpreting the results.

These conclusions are based on comparisons with degree-preserving randomized networks rather than raw triad counts alone. For example, Class 3 has the highest raw count in Department A (5,105), but Classes 8 and 13 have considerably higher Z-scores and are therefore more strongly over-represented relative to the null model.

## Contributions

| Member | Tasks and Contributions |
|---|---|
| Hussain Abbas | T1–T4: data loading, preprocessing, department ranking, parameter derivation, induced subgraphs, triad classification and census (`src/graph_utils.py`, `src/motifs.py`); census verification (`verify_census.py`); T8 interpretation; `requirements.txt`; README documentation |
| Ghulam Hussain | T5–T7: degree-preserving randomization, significance analysis and visualization (`src/randomization.py`, `src/significance.py`, `src/visualization.py`); main program integration (`src/main.py`); README improvements |

Both members contributed through their individual GitHub accounts using separate branches and pull requests.

## Dataset

The project uses the [email-Eu-core dataset](https://snap.stanford.edu/data/email-Eu-core.html) from the Stanford SNAP collection.

It is a directed network of email communication between members of a European research institution, containing 1,005 nodes, 25,571 original directed edges and 42 departments.

Original dataset files:

- [Email edge list](https://snap.stanford.edu/data/email-Eu-core.txt.gz)
- [Department labels](https://snap.stanford.edu/data/email-Eu-core-department-labels.txt.gz)

## Reference

Milo, R., Shen-Orr, S., Itzkovitz, S., Kashtan, N., Chklovskii, D., & Alon, U. (2002). Network motifs: Simple building blocks of complex networks. *Science, 298*(5594), 824–827. https://doi.org/10.1126/science.298.5594.824
