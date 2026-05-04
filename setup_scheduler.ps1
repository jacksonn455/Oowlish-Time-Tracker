$python = 'D:\Mercor\mercor_sprints\sprint_3\.venv\Scripts\pythonw.exe'
$script = 'C:\projetos\Oowlish-time-traker\main.py'
$days   = 'MON,TUE,WED,THU,FRI'

$tasks = @(
    @{ Name = 'OowlishPonto_0850'; Time = '08:50' },
    @{ Name = 'OowlishPonto_1200'; Time = '12:00' },
    @{ Name = 'OowlishPonto_1300'; Time = '13:00' },
    @{ Name = 'OowlishPonto_1800'; Time = '18:00' }
)

foreach ($task in $tasks) {
    schtasks /Create /TN $task.Name /TR "`"$python`" `"$script`"" /SC WEEKLY /D $days /ST $task.Time /F
    Write-Host "Tarefa criada: $($task.Name) às $($task.Time)"
}

Write-Host "Concluído!"