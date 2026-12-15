from setuptools import find_packages, setup

setup(
    name="dve",
    version="0.1.0",
    description="DSM-DVE: Design Verification Engine",
    python_requires=">=3.8",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    install_requires=[
        "Flask==2.3.2",
        "Flask-WTF==1.2.2",
        "Werkzeug==2.3.8",
        "mdg",
    ],
    extras_require={"dev": ["pytest==8.4.2", "wheel==0.48.0"]},
    entry_points={"console_scripts": ["dsm=dve.__main__:main"]},
    package_data={
        "dve": [
            "dve.ini",
            "templates/*.html",
            "static/*",
            "static/fonts/*",
            "static/img/*",
            "static/vendor/*",
            "static/vendor/*/*",
            "static/vendor/*/*/*",
            "static/vendor/*/*/*/*",
            "static/models/*",
        ]
    },
    include_package_data=True,
)
