from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="redOS",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Un système d'exploitation simulé en Python",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/redOS",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "Topic :: System :: Operating System",
    ],
    python_requires=">=3.7",
    install_requires=[
        "matplotlib>=3.5.0",
        "numpy>=1.21.0",
        "requests>=2.27.0",
        "asteval>=0.9.27",
        "ping3>=4.0.0",
    ],
    entry_points={
        "console_scripts": [
            "redOS=main:main",
        ],
    },
)
