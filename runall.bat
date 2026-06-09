@echo off
echo Starting all projects sequentially...

for /L %%i in (1,1,10) do (
    echo ============================================================
    echo PROJECT %%i
    echo ============================================================
    
    pushd project%%i
    for %%f in (*.py) do (
        echo RUNNING: %%f
        python "%%f"
        @REM goto :next_project

        echo.
    )

    @REM :next_project
    popd
)

echo All projects finished.
pause
