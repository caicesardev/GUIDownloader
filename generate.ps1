$ErrorActionPreference = "Stop"

$languages = "de", "es", "fr", "it", "pt_BR"

function Invoke-Tool {
    $tool = $args[0]
    $arguments = @($args | Select-Object -Skip 1)
    & $tool @arguments
    if ($LASTEXITCODE -ne 0) { throw "$tool failed with exit code $LASTEXITCODE" }
}

Push-Location (Join-Path $PSScriptRoot "app")
try {
    New-Item -ItemType Directory -Force translations | Out-Null
    foreach ($form in Get-ChildItem ui -Filter *.ui) {
        Invoke-Tool pyside6-uic "ui/$($form.Name)" -o "ui/$($form.BaseName)_ui.py"
    }
    $sources = Get-ChildItem ui, src -Recurse -Include *.ui, *.py -Exclude *_ui.py | Resolve-Path -Relative
    $translations = $languages | ForEach-Object { "translations/app_$_.ts" }
    Invoke-Tool pyside6-lupdate @sources -no-obsolete -locations none -ts @translations
    foreach ($translation in $translations) {
        Invoke-Tool pyside6-lrelease $translation
    }
    Invoke-Tool pyside6-rcc translations.qrc -o translations_rc.py
    Invoke-Tool pyside6-rcc images.qrc -o images_rc.py
    Invoke-Tool pyside6-rcc fonts.qrc -o fonts_rc.py
}
finally {
    Pop-Location
}
