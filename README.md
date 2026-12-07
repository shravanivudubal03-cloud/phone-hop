# phonehop

A Python command-line tool for checking Android phone connections using Android Debug Bridge (ADB).

## Project Description

phonehop aims to make transferring photos from an Android phone to a Mac easier and safer.

The current prototype includes a `doctor` command to check whether ADB is installed and whether an Android device is authorized.

## Features

- Check ADB installation.
- Detect connected Android devices.
- Check device authorization status.
- Display helpful error messages.

## Technologies Used

- Python
- Android Debug Bridge (ADB)
- Homebrew
- Git and GitHub

## Installation

Install Android Platform Tools:

```bash
brew install --cask android-platform-tools
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install phonehop:

```bash
python -m pip install -e .
```

## Usage

Check the available commands:

```bash
phonehop --help
```

Check ADB and phone connection:

```bash
phonehop doctor
```

## Current Project Status

This is an early prototype. The basic connection-checking command is implemented. Photo transfer functionality is planned for future development.

## Safety

The current prototype does not delete or modify files on the Android phone.


