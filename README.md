# Multistep Reaction Modeling Prototype

## Overview

This repository contains a **software prototype for modelling multistep reaction systems**
relevant to chemical and process industries. The main purpose of the code is the estimation of the weight of _product cakes_, given some assumed distribution of reaction yields, solution concentration and product density. The distribution of these parameters is modelled by empiric non-normal distributions.

The software is intended as a **research and development tool** rather than a
production-ready simulator.

---

## Background and Motivation

The implementation is relatively basic. 
The main motivation is to have a statistical estimate for the expected range of _sizes of product cakes_, given some assumed conditions:
- variable reaction yield
- variable number of steps in the reaction
- different products (including intermediates), which vary in solubility and density

Running, the example, you will get a distribution (from ~1000 simulations) for the sizes of cakes within ~ 5 min. 
To adapt the code for your use case, you may adapt the engineered distributions for the above mentioned parameters.

---

## Scope and Limitations

This project is a **prototype**:

- Emphasis on **model simplicity and clarity**, not computational performance
- No direct validation against industrial plant data

Users are encouraged to inspect, adapt, and extend the implementation.


## Development and Support

There are not concrete plans to continue this development. Feel free to use the code. If you find any bugs, please let me know. However, I will probably not have time for the implementation of any additional features, or improvements.

---

## Installation

Clone the repository:

```bash
git clone ...
cd multistep_reaction_yield
```

I recommend preparing a separate conda environment for installation.
Or alternatively using `micromamba`. A list of required packages is provided in `requirements.txt`.   

### Quick and Dirty installation

For a **quick and dirty installation**, you could run something like:
```bash
conda create -n "msreaction" python
conda activate msreaction
```
or  
```bash
micromamba create -n "msreaction" python
micromamba activate msreaction
```
and afterwards:
```bash
pip install .
```
which will install the package itself and the requirements at the same time.

Alternatively, the requirements could also be installed separetely:
```bash
pip install -r requirements.txt
```

### Test installation
If you successfully installed the module, running the following command in your terminal
```bash
python -c "import multistep_reaction_yield"
```
should not yield an error....


## Project Structure

```text
.
├── example/                        # jupyter notebook with example
├── multistep_reaction_yield/       # core functions
├── README.md
└── requirements.txt                # for installation of prototype
```

## Example Usage

Checkout the `examples/` directory, where you will find a _jupyter notebook_ which runs the whole pipeline, and some figures that explain the development a little bit.


## License

This project is released under the MIT License.
See the `LICENSE` file for details. 
All contributors are listed in `CONTIRBUTORS.md`.
This software is provided for research purposes only and comes without any guarantee of correctness or suitability for industrial use.
