; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.1.0"
#endif

[Setup]
AppId={{27771583-17F7-5560-A721-29E212047F01}
AppName=LED Gravity
AppVersion={#AppVersion}
AppVerName=LED Gravity {#AppVersion}
DefaultDirName={autopf}\LED Gravity
DefaultGroupName=LED Gravity
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDGravitySetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDGravity.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDGravity\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Gravity"; Filename: "{app}\LEDGravity.exe"
Name: "{autodesktop}\LED Gravity"; Filename: "{app}\LEDGravity.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDGravity.exe"; Description: "&Play LED Gravity now"; Flags: nowait postinstall skipifsilent
