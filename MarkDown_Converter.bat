@echo off
TITLE Markitdown Converter Launcher

echo Activating Conda environment 'markitdown'...
echo.

:: Call conda's activate script directly
call conda activate markitdown

:: Check if the activation was successful
if not "%CONDA_DEFAULT_ENV%"=="markitdown" (
    echo.
    echo [ERROR] Failed to activate the 'markitdown' environment.
    echo Please check if Anaconda is installed and the environment exists.
    echo.
    goto :end
)

echo.
echo Environment activated successfully.
echo Launching the Python GUI...
echo.

:: Run the python script located in the same directory as this .bat file
python "%~dp0MarkDown_Converter.py"

:end
echo.
echo Script finished. Press any key to close this window.
pause