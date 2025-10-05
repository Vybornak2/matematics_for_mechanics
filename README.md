# Mathematics for Mechanics - CTU Course Collection

This repository contains a collection of tasks and implementations for the Mathematics for Mechanics course at Czech Technical University (CTU). The coursework covers fundamental mathematical concepts essential for mechanical engineering applications.

## Course Overview

The course covers three main areas of advanced mathematics:

### 1. Tensor Calculus (Weeks 1-3)

- Orthogonal coordinate transformations
- Affine metric tensors
- Tensor operations and manipulations

### 2. Functional Analysis Fundamentals (Weeks 4-8)

- Metric and linear spaces
- Banach and Hilbert spaces
- Fixed point theorems
- Function space examples

### 3. Variational Calculus (Weeks 9-13)

- Functionals and their derivatives
- Convexity properties
- Extremum conditions for functionals
- Ritz and Euler methods for approximate determination of local minima

## Project Structure

```text
src/
├── task1/          # Tensor calculus tasks
├── task2/          # Orthogonal transformations
├── task3/          # Tensor operations
├── task4/          # Metric spaces
├── task5/          # Linear spaces
├── task6/          # Banach spaces
├── task7/          # Hilbert spaces
├── task8/          # Fixed point theorems
├── task9/          # Function spaces
├── task10/         # Functionals
├── task11/         # Functional derivatives
├── task12/         # Variational methods
├── var_calc/       # Variational calculus utilities
├── print_functions/ # Display and formatting utilities
├── dot_products.py # Dot product implementations
├── norms.py        # Norm calculations
├── tenzor_diff.py  # Tensor differentiation
└── main.py         # Main execution file
```

## Dependencies

- **NumPy**: Numerical computations and array operations
- **SymPy**: Symbolic mathematics and algebraic manipulations
- **Pandas**: Data analysis and manipulation

## Installation

1. Clone the repository:

```bash
git clone <repository-url>
cd matematics_for_mechanics
```

1. Install dependencies using pip:

```bash
pip install -e .
```

Or using uv (if available):

```bash
uv sync
```

## Course Topics Covered

### Tensor Calculus

- Coordinate system transformations
- Metric tensor properties
- Tensor algebra and operations

### Functional Analysis

- Properties of metric spaces
- Completeness in Banach spaces
- Inner product spaces (Hilbert spaces)
- Contraction mapping theorem

### Variational Calculus

- Functional optimization
- Euler-Lagrange equations
- Numerical approximation methods
- Boundary value problems

## Educational Purpose

This collection serves as:

- Reference implementation for course concepts
- Study material for mathematics for mechanics
- Practical examples of theoretical concepts
- Foundation for advanced mechanical engineering applications

## License

This project is intended for educational purposes as part of CTU coursework.

---

Czech Technical University - Mathematics for Mechanics Course
