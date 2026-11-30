# Oowlish Time Tracker

This project automates clock-in and clock-out on Oowlish's TimeTrex system using Python and Selenium.

## Features
- Automates login and punch (clock-in and clock-out) on the TimeTrex system
- Automatic punch scheduling via cron on a Linux server (or Windows Task Scheduler)

## Project Structure
- `main.py`: Main script to execute the punch automation
- `Ponto.py`: Class responsible for browser automation and interaction with TimeTrex
- `driver.py`: Selenium driver configuration
- `img/save.png`: Image used for automation (if necessary)
- `setup_scheduler.ps1`: PowerShell script to create scheduled tasks
- `remove_scheduler.ps1`: PowerShell script to remove scheduled tasks

## Prerequisites
- Python 3.11+
- Google Chrome installed
- [ChromeDriver](https://chromedriver.chromium.org/downloads) compatible with your Chrome version
- Install project dependencies:

```powershell
pip install -r requirements.txt
```

## Running on the Oracle server (recommended)

The script runs headless, so it can live on the Oracle VM (Ubuntu 22.04) and punch without your PC being on.

```bash
git clone https://github.com/jacksonn455/Oowlish-Time-Tracker.git ~/oowlish-ponto
cd ~/oowlish-ponto
cp .env.example .env && nano .env      # set USER and PASSWORD
bash deploy/setup_server.sh            # installs Chrome, venv, deps and the cron jobs
.venv/bin/python main.py               # manual test
```

The cron jobs run Monday to Friday at 08:50, 12:00, 13:00 and 18:00 (Sao Paulo time; written in UTC in the crontab because the VM is in UTC). Logs go to `logs/ponto.log`.

- Update: `git pull && bash deploy/setup_server.sh`
- Remove the schedule: `bash deploy/install_cron.sh --remove`

If you move to the server, run `./remove_scheduler.ps1` on Windows so the punch is not registered twice.

## Automatic Scheduling Setup (Windows)

1. Edit `main.py` to ensure your username and password are correct.
2. Run the PowerShell script to create the scheduled tasks:

```powershell
./setup_scheduler.ps1
```

This will create 4 tasks in Windows Task Scheduler, which will automatically run the punch script at the following times:
- 08:50 (clock-in)
- 12:00 (clock-out)
- 13:00 (clock-in)
- 18:00 (clock-out)

Tasks are created only for weekdays (Monday to Friday).

To remove the scheduled tasks, run:

```powershell
./remove_scheduler.ps1
```

## Notes
- Make sure the Python and script paths are correct in the `.ps1` files.
- The browser will open automatically at the scheduled times.
- Do not manually close the browser while the script is running.

---

## Author

| [<img src="https://avatars1.githubusercontent.com/u/46221221?s=460&u=0d161e390cdad66e925f3d52cece6c3e65a23eb2&v=4" width=115><br><sub>@jacksonn455</sub>](https://github.com/jacksonn455) |
| :---: |
