from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="trio-python",
    version="0.1.0",
    author="MachineFi",
    author_email="support@machinefi.com",
    description="Python SDK for Trio - Turn live streams into AI data sources",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/machinefi/trio-python",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: Apache Software License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Multimedia :: Video",
    ],
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.28.0",
    ],
    keywords="trio ai video streaming youtube live computer-vision",
    project_urls={
        "Documentation": "https://docs.machinefi.com",
        "Source": "https://github.com/machinefi/trio-python",
        "Bug Tracker": "https://github.com/machinefi/trio-python/issues",
    },
)
