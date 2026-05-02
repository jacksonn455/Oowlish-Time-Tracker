# PowerShell script to remove all Oowlish Time Tracker scheduled tasks

$tasks = @(
    'OowlishPonto_0850',
    'OowlishPonto_1200',
    'OowlishPonto_1300',
    'OowlishPonto_1800'
)

foreach ($task in $tasks) {
    schtasks /Delete /TN $task /F
}

Write-Host "All OowlishPonto scheduled tasks have been removed."
