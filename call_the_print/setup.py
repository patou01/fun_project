from setuptools import setup, find_packages

setup(
    name="call_the_print",
    version="0.1.0",
    packages=find_packages(),
    entry_points={
        'console_scripts': [
            'call_me_maybe=call_the_print.cli:main',
        ],
    },
    python_requires='>=3.6',
)
