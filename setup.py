from setuptools import setup, find_packages

def read_requirements(filename="requirements.txt"):
    """NOTE: This is not really best practice,
    but for the prototype, I merge 
    `requirements` and `install_requires`
    """
    with open(filename, encoding="utf-8") as f:
        return [
            line.strip()
            for line in f
            if line.strip() and not line.startswith("#")
        ]

setup(
    name="multistep_reaction_yield",
    version="0.1.0",
    author="Patrick Q.",
    description="Prototype software for modelling multistep reaction systems",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/clownshift/multistep_reaction_yield",
    packages=find_packages(exclude=("examples")),
    python_requires=">=3.8",  # arbitrary choice of modern Python3 version.
    install_requires=read_requirements(),
    license="MIT",
    include_package_data=True,
)
