
from pathlib import Path

workflow = """name: Build CariClient

on:
  workflow_dispatch:
  push:
    branches:
      - main

permissions:
  contents: read

jobs:
  build:
    runs-on: ubuntu-latest

    steps:
      - name: Download source
        uses: actions/checkout@v5

      - name: Install Java 21
        uses: actions/setup-java@v5
        with:
          distribution: temurin
          java-version: '21'

      - name: Setup Gradle
        uses: gradle/actions/setup-gradle@v4

      - name: Build CariClient
        run: gradle build

      - name: Upload CariClient
        uses: actions/upload-artifact@v6
        with:
          name: CariClient
          path: build/libs/*.jar
          if-no-files-found: error
"""

path = Path(".github/workflows/main.yml")
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text(workflow, encoding="utf-8")

print("CariClient workflow обновлён!")
print("Файл:", path)
