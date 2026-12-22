@echo off
setlocal
for /f "tokens=2 delims=:" %%C in ('chcp') do for %%D in (%%C) do set "ORIGINAL_CODE_PAGE=%%D"
chcp 65001 >nul

rem Build a Word document from the chapters.
rem Usage: generate_docx.bat [--draft] [--no-open]
rem   --draft    Permitir marcadores [PESQUISA NECESSARIA] e escrever LIVRO_RASCUNHO.docx.
rem   --no-open  Do not open the file or pause (use this for automated runs).
rem The previous document is only replaced after a successful conversion.

set "SCRIPTS=%~dp0"
set "MANUSCRIPT=%~dp0..\..\..\Manuscrito"
set "COMBINED=%MANUSCRIPT%\LIVRO_COMPILADO.md"
set "REFERENCE=%SCRIPTS%reference.docx"
set "FILTER=%SCRIPTS%page_breaks.lua"
set "OUTPUT=%MANUSCRIPT%\LIVRO.docx"
set "STRICT=-Strict"
set "OPEN=1"

:parse
if "%~1"=="" goto parsed
if /i "%~1"=="--draft" (
    set "OUTPUT=%MANUSCRIPT%\LIVRO_RASCUNHO.docx"
    set "STRICT="
    shift
    goto parse
)
if /i "%~1"=="--no-open" (
    set "OPEN=0"
    shift
    goto parse
)
echo Opção desconhecida: %~1
set "CODE=2"
goto fail

:parsed
where pandoc >nul 2>&1
if errorlevel 1 (
    echo Erro: o Pandoc não está instalado. Seus arquivos não foram alterados.
    echo Instale-o a partir de https://pandoc.org/installing.html
    set "CODE=1"
    goto fail
)

if not exist "%REFERENCE%" (
    powershell -NoProfile -ExecutionPolicy Bypass -File "%SCRIPTS%prepare_word_template.ps1"
    if errorlevel 1 echo Nota: não foi possível criar o modelo Word; será usada a formatação padrão do Pandoc.
)

powershell -NoProfile -ExecutionPolicy Bypass -File "%SCRIPTS%combine_chapters.ps1" %STRICT%
set "CODE=%ERRORLEVEL%"
if "%CODE%"=="3" echo Para criar uma cópia de revisão com os marcadores, execute: generate_docx.bat --draft
if not "%CODE%"=="0" goto fail

set "TEMP_DOCX=%MANUSCRIPT%\.book_%RANDOM%%RANDOM%.docx"
if exist "%REFERENCE%" (
    pandoc -s "%COMBINED%" -o "%TEMP_DOCX%" --from markdown --to docx --lua-filter="%FILTER%" --reference-doc="%REFERENCE%"
) else (
    pandoc -s "%COMBINED%" -o "%TEMP_DOCX%" --from markdown --to docx --lua-filter="%FILTER%"
)
if errorlevel 1 (
    if exist "%TEMP_DOCX%" del "%TEMP_DOCX%"
    echo Erro: o Pandoc não conseguiu criar o documento. O documento anterior foi preservado.
    set "CODE=1"
    goto fail
)

move /y "%TEMP_DOCX%" "%OUTPUT%" >nul
if errorlevel 1 (
    if exist "%TEMP_DOCX%" del "%TEMP_DOCX%"
    echo Erro: não foi possível substituir o arquivo Word. Feche-o no Word e tente novamente.
    set "CODE=1"
    goto fail
)

echo Documento Word pronto: %OUTPUT%
if "%OPEN%"=="1" (
    start "" "%OUTPUT%"
    pause
)
if defined ORIGINAL_CODE_PAGE chcp %ORIGINAL_CODE_PAGE% >nul
exit /b 0

:fail
if "%OPEN%"=="1" pause
if defined ORIGINAL_CODE_PAGE chcp %ORIGINAL_CODE_PAGE% >nul
exit /b %CODE%
