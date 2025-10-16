from setuptools import setup, find_packages

setup(
    name="glynnefw",
    version="0.1.0",
    packages=find_packages(),
    include_package_data=True,  # importante
    package_data={
        "glynne_fw": ["glynne_Agents.zip"],  # incluimos el zip
    },
    install_requires=[
        "requests"
    ],
    entry_points={
        "console_scripts": [
            "glynne_fw=glynne_fw.installer:descargar_framework"
        ]
    },
)
