#define MyAppName "Inkframe"
#define MyAppVersion "0.1.3"
#define MyAppPublisher "Inkframe contributors"

[Setup]
AppId={{7D5DB69A-6DD8-4C80-9470-7B27095D197F}}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\Inkframe
DefaultGroupName=Inkframe
DisableProgramGroupPage=yes
OutputDir=..\..\release
OutputBaseFilename=Inkframe-Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
ArchitecturesInstallIn64BitMode=x64
UninstallDisplayIcon={app}\Inkframe.exe

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional shortcuts:"; Flags: unchecked

[Files]
Source: "..\..\dist\Inkframe\Inkframe.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\Inkframe"; Filename: "{app}\Inkframe.exe"
Name: "{autodesktop}\Inkframe"; Filename: "{app}\Inkframe.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\Inkframe.exe"; Description: "Launch Inkframe Studio"; Flags: postinstall nowait skipifsilent
