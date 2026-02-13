from setuptools import setup, find_packages

setup(
    name="print_from_env",
    version="0.1.0",
    packages=find_packages(),
    entry_points={
        'console_scripts': [
            'hello_1=print_from_env.cli:main',
        ],
    },
    python_requires='>=3.6',
)
