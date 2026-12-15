# It's My PC

**It's My PC** is a Windows desktop utility for changing file and folder permissions.
It provides a small Tkinter interface for applying ownership and access-control
changes recursively to a selected folder.

## Download

You can either clone the Git repository or download it straight from the [GitHub releases]([https://github.com/Hiroshi-Kelner/It-s-my-PC/releases) page. 

## Features

- Remove read-only attributes from a folder and everything beneath it
- Take ownership recursively
- Grant full control to the current Windows user
- Grant full control to the Administrators group

## Requirements

- Windows
- Python 3
- Administrator privileges for restricted folders

The application uses Python's standard library and does not require third-party
runtime packages. PyInstaller is only needed to create an executable.

## Run from source

From a Command Prompt or PowerShell in the project directory:

```powershell
py main.py
```

Run the terminal as Administrator when the selected folder requires elevated
permissions.

## Usage

1. Start **It's My PC**.
2. Select a target folder with **Browse**.
3. Choose one or more actions:
   - Remove Read-Only Attributes
   - Take Ownership
   - Grant Full Control to Current User
   - Grant Full Control to Administrators
4. Click **Apply Changes**.

The selected actions apply recursively to the target folder and its contents.
Status messages and errors appear in the application.

## Build an executable

Install PyInstaller in your Python environment:

```powershell
pip install pyinstaller
```

Then run export.bat

The script activates `.venv\Scripts\activate.bat` if a virtual environment exists,
then creates a one-folder, windowed executable in `dist\main\`. Note that you do not actually need to open a virtual environment at all if you have PyInstaller installed globally. Just open the export.bat file. 

## Project files

- `main.py` - application source
- `icon.ico` - application icon
- `export.bat` - Windows build helper
- `main.spec` - PyInstaller specification
- `dist\main\main.exe` - built executable

## Warning

Ownership and permission changes can affect access to files and applications.
Review the target folder and selected options carefully before applying changes.
