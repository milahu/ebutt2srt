#!/usr/bin/env python

from setuptools import setup

setup(
    name="ebutt2srt",
    version="0.1.0",
    modules=["ebutt2srt"],
    install_requires=[
        "lxml",
    ],
    entry_points={
        'console_scripts': [
            'ebutt2srt=ebutt2srt:main',
        ]
    },
)
