from setuptools import find_packages, setup


setup(
    name="emotion-detector",
    version="1.0.0",
    description="Emotion detection web application",
    packages=find_packages(),
    install_requires=["Flask>=3.0,<4", "requests>=2.31,<3"],
)
