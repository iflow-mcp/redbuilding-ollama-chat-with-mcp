from setuptools import setup, find_packages

setup(
    name="iflow-mcp_redbuilding_ollama-chat-with-mcp",
    version="0.1.0",
    packages=find_packages(),
    package_data={'backend': ['*.json', '*.txt']},
    install_requires=[
        "fastapi",
        "uvicorn",
        "pydantic",
        "pymongo",
        "ollama",
        "mysql-connector-python",
        "python-dotenv",
        "httpx",
        "mcp",
        "fastmcp",
        "requests",
        "youtube-transcript-api",
        "pytube",
        "yt-dlp",
        "pandas",
        "numpy",
        "matplotlib",
        "seaborn",
    ],
    entry_points={
        'console_scripts': [
            'ollama-chat-mcp=backend.server_search:main',
        ],
    },
    python_requires='>=3.11',
)