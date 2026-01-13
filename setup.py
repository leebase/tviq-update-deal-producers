"""Setup configuration for TVIQ Automated Publisher Update."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="tviq-upd-publisher",
    version="0.1.0",
    author="",
    author_email="",
    description="Automated system for managing publisher updates in TVIQ",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        # Add dependencies from requirements.txt here
    ],
    entry_points={
        "console_scripts": [
            "tviq-publisher-update=src.main:main",
        ],
    },
)
