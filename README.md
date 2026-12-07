# Pet Care Simulator

A desktop pet-care game built with Python, Tkinter, and SQLite. Adopt a pet, take care of it, watch its statistics change, and review a timestamped history of your actions.

## Features

- Graphical interface for adopting a Bird, Cat, Dog, Bunny, or Pig
- Feed, Play, Clean, Sleep, and Pet actions
- Happiness, wellness, energy, and hunger statistics
- SQLite database stores pets, current statistics, and action history
- Each care action is recorded with a timestamp and the changes it caused
- Separate frontend, backend, and database modules

## Requirements

- Python 3.10 or newer
- Tkinter (included with most standard Python installations)
- PyInstaller (only needed to build the Windows executable)

## Run from source

Open a terminal in this project folder and run:

```bash
python main.py
```

The SQLite database is created automatically in the `database` folder when running from source. In the packaged Windows app, the database is stored in the user's application-data folder so it remains writable.

## Build the Windows executable

On a Windows computer with Python installed:

1. Open this project folder.
2. Double-click `create_exe.bat`.
3. Wait for the build to finish.
4. Find `PetCareSimulator.exe` in the generated `dist` folder.

The batch file installs PyInstaller and packages the app. A native Windows `.exe` must be built on Windows; running this batch file on macOS will not create a Windows executable.

## Project structure

```text
Pet-Care-Simulator/
├── main.py
├── create_exe.bat
├── requirements.txt
├── README.md
├── frontend/
│   └── gui.py
├── backend/
│   ├── pet.py
│   ├── actions.py
│   └── game_logic.py
└── database/
    ├── database.py
    └── pet_care.db  (created automatically)
```

## AI assistance and development notes

AI assistance was used to review the existing project, identify portability and packaging issues, and help improve the application structure and documentation. The project was tested by checking Python syntax and exercising the database/backend workflow. The developer should run the graphical application on their own computer and verify the Windows executable on Windows before submission.
