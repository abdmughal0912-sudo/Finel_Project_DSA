# from setuptools import setup, find_packages

setup(
    name="mystl",
    version="1.0.0",
    author="Abdullah",
    author_email="abdmughal0912@gmail.com",
    description="A custom STL-inspired Data Structures Library in Python",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[],  # No external dependencies
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Education",
        "Topic :: Software Development :: Libraries",
    ],
)