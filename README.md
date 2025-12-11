# To-Do system

En enkel to-do nettside laget i Flask.  
Man kan legge til oppgaver, se liste, markere som fullført og slette.

---

## Hva som er med

- `app_sqlite.py` – Flask-app som kjører på PC med SQLite
- `app.py` – Flask-app som er laget for Raspberry Pi + MariaDB
- `schema.sql` – lager database og tabell (til MariaDB)
- `templates/index.html` – forsiden med oppgaver
- `templates/add.html` – skjema for ny oppgave
- `static/styles.css` – stil/utseende
- `todo.db` – SQLite-database som lages automatisk

---

## Kjøre på PC (SQLite)

1. Installer pakker:

   ```bash
   pip install -r requirements.txt
Start appen:

bash

python app_sqlite.py
Åpne nettleser og gå til:

cpp

http://127.0.0.1:5000
Her kan jeg legge til, fullføre og slette oppgaver. Data lagres i todo.db.

Oppsettet på Pi ville vært sånn her:

sudo apt install python3 python3-pip mariadb-server git
pip3 install -r requirements.txt
sudo systemctl start mariadb
sudo mariadb < schema.sql
python3 app.py


Jeg hadde masse problemer med pc min på grunn av den ble helt restartet så jeg mistet alt på den og i tilleg var det mye error når jeg prøvde meg på raspberry pi og når jeg først begynte å klare det stoppet kabelen til pi å funke, så jeg fikk ikke testet dette ferdig.
Derfor viser jeg løsningen med app_sqlite.py på PC, men funksjonen er den samme.